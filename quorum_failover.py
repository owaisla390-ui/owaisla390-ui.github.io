
import time
from dataclasses import dataclass
from typing import Dict, Optional
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.exceptions import InvalidSignature

@dataclass
class QuorumApprovalRequest:
    tx_id: str
    amount_usd: str
    beneficiary_iban: str
    created_at: float
    ttl_seconds: int = 600  # 10-minute deterministic fail-closed TTL
    required_signers: int = 1
    authorized_keys: Dict[str, Ed25519PublicKey] = None  # e.g. {"CFO_PRIMARY": pub1, "DEPUTY_CFO_BACKUP": pub2}

    def evaluate_quorum(self, signatures: Dict[str, bytes], now: Optional[float] = None) -> dict:
        current_time = now or time.time()
        remaining = int((self.created_at + self.ttl_seconds) - current_time)

        # 1. Fail-Closed TTL Check (Auto-cancel if CFO does not respond within 10 mins)
        if remaining <= 0:
            return {
                "status": "EXPIRED_AUTO_CANCELLED",
                "reason": f"Executive quorum timed out after {self.ttl_seconds}s (fail-closed).",
                "remaining_seconds": 0,
                "approved_by": []
            }

        # 2. Multi-Signer Failover Quorum (CFO Primary OR Deputy CFO Backup)
        payload = f"{self.tx_id}|{self.amount_usd}|{self.beneficiary_iban}|{int(self.created_at)}".encode()
        verified_signers = []

        for signer_id, sig_bytes in (signatures or {}).items():
            pub_key = (self.authorized_keys or {}).get(signer_id)
            if pub_key:
                try:
                    pub_key.verify(sig_bytes, payload)
                    verified_signers.append(signer_id)
                except InvalidSignature:
                    continue

        if len(verified_signers) >= self.required_signers:
            return {
                "status": "APPROVED_QUORUM_MET",
                "approved_by": verified_signers,
                "quorum": f"{len(verified_signers)}-of-{len(self.authorized_keys or {})}",
                "remaining_seconds": remaining
            }

        return {
            "status": "PENDING_EXECUTIVE_QUORUM",
            "approved_by": verified_signers,
            "quorum": f"{len(verified_signers)}-of-{len(self.authorized_keys or {})}",
            "remaining_seconds": remaining
        }
