const hre = require("hardhat");

async function main() {
  const provider = hre.ethers.provider;

  // First 3 Ganache accounts
  const deployerPrivateKey = "0x8936e318a97629e130aec152943aa37160d65adbde3b73e5f6b6e3f9a00ae845";
  const user1PrivateKey = "0x270bb52900710d689c141d2dabdee8e4c908088e1f992a3d64648856cddeb4b0";
  const user2PrivateKey = "0x4d2a5e8b8c13ef3696299c776d820ed0d35781290d3e6a6dda8b4d9b4e04c5f1";

  const owner = new hre.ethers.Wallet(deployerPrivateKey, provider);
  const user1 = new hre.ethers.Wallet(user1PrivateKey, provider);
  const user2 = new hre.ethers.Wallet(user2PrivateKey, provider);

  const tokenAddress = "0x4F3672C84697136d73B681d1Cf16e243AF117fdD";
  const Token = await hre.ethers.getContractFactory("CarbonCreditToken");
  const token = Token.attach(tokenAddress);

  // Listen to all Transfer events (mint, transfer, burn)
  token.on("Transfer", (from, to, amount, event) => {
    if (from === hre.ethers.ZeroAddress) {
      console.log(`💡 Minted ${hre.ethers.formatUnits(amount, 18)} tokens to ${to}`);
    } else if (to === hre.ethers.ZeroAddress) {
      console.log(`💡 Burned ${hre.ethers.formatUnits(amount, 18)} tokens from ${from}`);
    } else {
      console.log(`💡 Transferred ${hre.ethers.formatUnits(amount, 18)} tokens from ${from} to ${to}`);
    }
  });

  // Mint 500 tokens to user1
  let tx = await token.mint(user1.address, hre.ethers.parseUnits("500", 18));
  await tx.wait();
  console.log(`💰 Minted 500 tokens to user1: ${user1.address}`);

  // Transfer 200 tokens from user1 to user2
  tx = await token.connect(user1).transfer(user2.address, hre.ethers.parseUnits("200", 18));
  await tx.wait();
  console.log(`🔄 Transferred 200 tokens from user1 to user2`);

  // Burn 100 tokens from user2
  tx = await token.connect(user2).burn(hre.ethers.parseUnits("100", 18));
  await tx.wait();
  console.log(`🔥 Burned 100 tokens from user2`);

  // Check balances
  const balanceOwner = await token.balanceOf(owner.address);
  const balanceUser1 = await token.balanceOf(user1.address);
  const balanceUser2 = await token.balanceOf(user2.address);

  console.log("💼 Balances:");
  console.log("Owner:", hre.ethers.formatUnits(balanceOwner, 18));
  console.log("User1:", hre.ethers.formatUnits(balanceUser1, 18));
  console.log("User2:", hre.ethers.formatUnits(balanceUser2, 18));
}

main().catch((err) => {
  console.error(err);
  process.exitCode = 1;
});
