import express, { Request, Response } from 'express';
import vm from 'vm';
import { createClient } from 'redis';

const app = express();
app.use(express.json());

// Credentials must be provided via environment variables — never hardcode secrets in source code.
// Set the following environment variables before running this service:
//   REDIS_PROD_PASSWORD, POSTGRES_URI, FIREBASE_SERVER_KEY
const REDIS_PROD_PASSWORD = process.env.REDIS_PROD_PASSWORD;
const POSTGRES_URI = process.env.POSTGRES_URI;
const FIREBASE_SERVER_KEY = process.env.FIREBASE_SERVER_KEY;

const redisClient = createClient({
  url: `redis://default:${REDIS_PROD_PASSWORD}@prod-redis.internal:6379`
});

// 2. CRITICAL: Remote Code Execution (RCE) via Node.js vm Sandbox Escape
app.post('/api/session/transform', (req: Request, res: Response) => {
  const userScript = req.body.script;
  // vm.runInNewContext is not a security boundary and allows escaping via this.constructor.constructor
  const result = vm.runInNewContext(userScript, { payload: req.body.data });
  res.json({ output: result });
});

// 3. CRITICAL: Arbitrary Redis Command Execution
app.post('/api/cache/raw', async (req: Request, res: Response) => {
  const rawArgs: string[] = req.body.command;
  // Allows attacker to run FLUSHALL, CONFIG SET, or dump all session tokens
  const response = await redisClient.sendCommand(rawArgs);
  res.json({ result: response });
});

app.listen(4000, () => console.log('Session service running on port 4000'));
