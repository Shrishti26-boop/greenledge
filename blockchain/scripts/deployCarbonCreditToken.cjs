const hre = require("hardhat");

async function main() {
  const [deployer] = await hre.ethers.getSigners();

  const initialSupply = 1000; // 1000 CCT tokens initially
  const CarbonCreditToken = await hre.ethers.getContractFactory("CarbonCreditToken");

  // In ethers v6, deploy() already returns a deployed contract
  const token = await CarbonCreditToken.deploy(initialSupply);

  console.log("CarbonCreditToken deployed to:", token.target); // use .target in v6
  console.log("Deployer address:", deployer.address);
}

main().catch((err) => {
  console.error(err);
  process.exitCode = 1;
});
