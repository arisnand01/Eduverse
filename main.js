import './app.js'
import Web3 from 'web3';

async function initWeb3() {
  if (window.ethereum) {
    window.web3 = new Web3(window.ethereum);
    try {
      await window.ethereum.request({ method: 'eth_requestAccounts' });
      console.log('Wallet connected');
    } catch (err) {
      console.error('User denied wallet access');
    }
  } else if (window.web3) {
    window.web3 = new Web3(window.web3.currentProvider);
  } else {
    console.warn('No web3 provider found. Use MetaMask.');
  }
}

// Fetch deployed contract info from backend
async function getContractInfo() {
  try {
    const res = await fetch('/api/deployed_contract');
    if (!res.ok) return null;
    const json = await res.json();
    return json;
  } catch (e) {
    console.error('Failed to fetch contract info', e);
    return null;
  }
}

async function mintBadge(uri) {
  const info = await getContractInfo();
  if (!info || !info.address || !info.abi) {
    alert('Contract not deployed or info unavailable.');
    return;
  }
  const web3 = window.web3;
  const accounts = await web3.eth.getAccounts();
  if (!accounts || accounts.length === 0) {
    alert('Please connect your wallet first.');
    return;
  }
  const account = accounts[0];
  const contract = new web3.eth.Contract(info.abi, info.address);
  try {
    const gas = await contract.methods.mintBadge(account, uri).estimateGas({ from: account });
    const tx = await contract.methods.mintBadge(account, uri).send({ from: account, gas });
    console.log('Mint tx', tx);
    alert('Badge minted! TX: ' + tx.transactionHash);
  } catch (err) {
    console.error(err);
    alert('Mint failed: ' + (err.message || err));
  }
}

// expose to window for UI buttons
window.initWeb3 = initWeb3;
window.mintBadge = mintBadge;

initWeb3();
console.log('EduVerse frontend module loaded')
