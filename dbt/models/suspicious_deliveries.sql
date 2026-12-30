SELECT
    delivery_id,
    customer_id,
    delivery_status,
    risk_score,
    risk_level,
    CASE
        WHEN delivery_status = 'Delivered'
         AND (gps_match = 0 OR proof_of_delivery = 0
              OR customer_confirmed = 0)
        THEN 'MANUAL_VERIFICATION'
        ELSE 'NORMAL'
    END AS delivery_verdict
FROM public.deliveries
