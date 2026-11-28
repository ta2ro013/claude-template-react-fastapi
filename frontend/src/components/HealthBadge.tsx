import { useEffect, useState } from "react";

import { getHealth } from "../api/health.ts";

type Status = "loading" | "ok" | "down";

export function HealthBadge() {
  const [status, setStatus] = useState<Status>("loading");

  useEffect(() => {
    let cancelled = false;
    getHealth()
      .then(() => {
        if (!cancelled) {
          setStatus("ok");
        }
      })
      .catch(() => {
        if (!cancelled) {
          setStatus("down");
        }
      });
    return () => {
      cancelled = true;
    };
  }, []);

  const label = status === "ok" ? "API 接続中" : status === "down" ? "API 未接続" : "API 確認中";

  return (
    <p className={`health health-${status}`} role="status">
      {label}
    </p>
  );
}
