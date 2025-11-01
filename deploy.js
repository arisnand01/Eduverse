const hre = require("hardhat");
const fs = require('fs');

async function main() {
  const EduVerse = await hre.ethers.getContractFactory("EduVerseBadge");
  const edu = await EduVerse.deploy();
  await edu.deployed();
  console.log("EduVerseBadge deployed to:", edu.address);
  const abi = JSON.parse(edu.interface.format('json'));
  fs.writeFileSync('../deployed_contract.json', JSON.stringify({address: edu.address, abi}, null, 2));
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
