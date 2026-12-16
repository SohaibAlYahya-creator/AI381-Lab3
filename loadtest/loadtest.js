import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '30s', target: 10 },
    { duration: '45s', target: 25 },
    { duration: '90s', target: 40 },
    { duration: '30s', target: 0 }
  ]
};

export default function () {
  const payload = JSON.stringify({
    tenure_months: Math.floor(Math.random() * 100) + 1,
    monthly_charges: Math.random() * 120 + 20,
    contract: ['month-to-month','one-year','two-year'][Math.floor(Math.random()*3)],
    internet_service: ['dsl','fiber','none'][Math.floor(Math.random()*3)],
    support_calls: Math.floor(Math.random() * 15)
  });

  const response = http.post(
    'http://churn-api.default.svc.cluster.local/predict',
    payload,
    { headers: { 'Content-Type': 'application/json' } }
  );

  check(response, {
    'status is 200': (r) => r.status === 200
  });

  sleep(0.1);
}
