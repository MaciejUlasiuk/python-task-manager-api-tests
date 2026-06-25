const { spawn } = require("child_process");
const http = require("http");
const path = require("path");

const cwd = __dirname;
const url = "http://127.0.0.1:4173/";

function waitForServer(timeoutMs = 10000) {
  const startedAt = Date.now();

  return new Promise((resolve, reject) => {
    const check = () => {
      const request = http.get(url, (response) => {
        response.resume();
        if (response.statusCode === 200) {
          resolve();
          return;
        }
        retry();
      });

      request.on("error", retry);
      request.setTimeout(1000, () => {
        request.destroy();
        retry();
      });
    };

    const retry = () => {
      if (Date.now() - startedAt > timeoutMs) {
        reject(new Error("Demo site did not start in time"));
        return;
      }
      setTimeout(check, 200);
    };

    check();
  });
}

function run(command, args) {
  return new Promise((resolve) => {
    const child = spawn(command, args, {
      cwd,
      shell: true,
      stdio: "inherit"
    });

    child.on("exit", (code) => resolve(code ?? 1));
  });
}

async function main() {
  const npx = process.platform === "win32" ? "npx.cmd" : "npx";
  const server = spawn("node", [path.join(cwd, "serve-demo-site.cjs")], {
    cwd,
    stdio: "ignore",
    windowsHide: true
  });

  try {
    await waitForServer();
    const code = await run(npx, ["playwright", "test", "--reporter=line"]);
    process.exitCode = code;
  } finally {
    server.kill();
  }
}

main().catch((error) => {
  console.error(error.message);
  process.exit(1);
});
