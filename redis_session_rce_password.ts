import express, { Request, Response } from 'express';
import vm from 'vm';
import { createClient } from 'redis';

const app = express();
app.use(express.json());

// 1. CRITICAL: Hardcoded Redis & Database Passwords (Triggers Secret Scanning)
const REDIS_PROD_PASSWORD = "ProdRedisMasterPassword!2026";
const POSTGRES_URI = "postgresql://postgres:SuperSecretPostgresPass99@prod-pg.internal:5432/core";
const FIREBASE_SERVER_KEY = "AAAA9x8y7z6:APA91bFakeFirebaseServerKeyMaterialForTesting00001";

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
