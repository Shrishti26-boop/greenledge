// blockchain/scripts/deploy.cjs
const fs = require("fs");
const path = require("path");
const hre = require("hardhat");

async function main() {
  const [deployer] = await hre.ethers.getSigners();
  console.log("Deploying with account:", deployer.address);

  // initial supply in human units (1000 tokens) -> convert to smallest unit
  const initialSupply = hre.ethers.parseUnits("1000", 18); // BigInt

  const Carbon = await hre.ethers.getContractFactory("CarbonCreditToken");
  const carbon = await Carbon.deploy(initialSupply);
  // wait for v6 deployment
  await carbon.waitForDeployment();

  // address in ethers v6:
  const address = carbon.target;
  console.log("CarbonCreditToken deployed to:", address);

  // read ABI via Hardhat artifacts helper
  const artifact = await hre.artifacts.readArtifact("CarbonCreditToken");

  const out = {
    address,
    abi: artifact.abi,
  };

  // write deployed.json to project root (two levels up from blockchain/scripts)
  const outPath = path.join(__dirname, "..", "..", "deployed.json");
  fs.writeFileSync(outPath, JSON.stringify(out, null, 2), "utf8");
  console.log("Wrote deployed.json to:", outPath);
}

main().catch((err) => {
  console.error(err);
  process.exitCode = 1;
});
