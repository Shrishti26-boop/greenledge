// blockchain/scripts/interact.cjs
const hre = require("hardhat");
const fs = require("fs");
const path = require("path");

async function main() {
const provider = hre.ethers.provider;

require('dotenv').config();

const deployerPrivateKey = process.env.DEPLOYER_PRIVATE_KEY;
const user1PrivateKey    = process.env.USER1_PRIVATE_KEY;
const user2PrivateKey    = process.env.USER2_PRIVATE_KEY;


  const deployer = new hre.ethers.Wallet(deployerPrivateKey, provider);
  const user1 = new hre.ethers.Wallet(user1PrivateKey, provider);
  const user2 = new hre.ethers.Wallet(user2PrivateKey, provider);

  // Load deployed.json
  const deployedPath = path.join(__dirname, "..", "..", "deployed.json");
  const deployed = JSON.parse(fs.readFileSync(deployedPath, "utf8"));

  const Token = await hre.ethers.getContractFactory("CarbonCreditToken");
  const token = Token.attach(deployed.address);

  // Listen to Transfer events
  token.on("Transfer", (from, to, amount, event) => {
    if (from === hre.ethers.ZeroAddress) {
      console.log(`💡 Minted ${hre.ethers.formatUnits(amount, 18)} tokens to ${to}`);
    } else if (to === hre.ethers.ZeroAddress) {
      console.log(`💡 Burned ${hre.ethers.formatUnits(amount, 18)} tokens from ${from}`);
    } else {
      console.log(`💡 Transferred ${hre.ethers.formatUnits(amount, 18)} tokens from ${from} to ${to}`);
    }
  });

  // Mint 500 tokens to user1 (owner must be the deployer address that is the contract owner)
  let tx = await token.connect(deployer).mint(user1.address, hre.ethers.parseUnits("500", 18));
  await tx.wait();
  console.log(`💰 Minted 500 tokens to user1: ${user1.address}`);

  // Transfer 200 tokens from user1 to user2
  tx = await token.connect(user1).transfer(user2.address, hre.ethers.parseUnits("200", 18));
  await tx.wait();
  console.log(`🔄 Transferred 200 tokens from user1 to user2`);

  // Burn 100 tokens from user2 (user2 must have tokens)
  tx = await token.connect(user2).burn(hre.ethers.parseUnits("100", 18));
  await tx.wait();
  console.log(`🔥 Burned 100 tokens from user2`);

  // Print balances
  const bOwner = await token.balanceOf(deployer.address);
  const b1 = await token.balanceOf(user1.address);
  const b2 = await token.balanceOf(user2.address);

  console.log("Balances:");
  console.log("Owner:", hre.ethers.formatUnits(bOwner, 18));
  console.log("User1:", hre.ethers.formatUnits(b1, 18));
  console.log("User2:", hre.ethers.formatUnits(b2, 18));
}

main().catch((err) => {
  console.error(err);
  process.exitCode = 1;
});
