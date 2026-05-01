const hre = require("hardhat");

async function main() {
  const signers = await hre.ethers.getSigners();

  console.log("Available accounts:");
  signers.forEach((s, i) => console.log(`${i}: ${s.address}`));

  // Send 0.01 ETH from first signer to itself
  const tx = await signers[0].sendTransaction({
    to: signers[0].address,
    value: hre.ethers.parseEther("0.01"),
  });

  console.log("Transaction hash:", tx.hash);
  await tx.wait();
  console.log("Transaction confirmed!");
}

main().catch((err) => {
  console.error(err);
  process.exitCode = 1;
});
