const hre = require("hardhat");

async function main() {
  const signers = await hre.ethers.getSigners();
  console.log("Available Accounts:");
  for (const s of signers) {
    console.log("🧾", s.address);
  }
}

main().catch((err) => {
  console.error(err);
  process.exitCode = 1;
});
