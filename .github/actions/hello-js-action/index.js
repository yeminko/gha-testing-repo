const core = require("@actions/core");

async function run() {
  try {
    const name = core.getInput("who-to-greet");
    const message = `Hello, ${name}!`;

    console.log(message);

    const timestamp = new Date().toISOString();
    core.setOutput("greeting-time", timestamp);
  } catch (error) {
    core.setFailed(error.message);
  }
}

run();
