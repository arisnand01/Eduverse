// Basic interactions: wallet connect simulation and parallax background effect
document.addEventListener('DOMContentLoaded', () => {
  const walletBtn = document.getElementById('connect-wallet');
  walletBtn.addEventListener('click', async () => {
    if (window.ethereum) {
      try {
        const accounts = await ethereum.request({ method: 'eth_requestAccounts' });
        alert('Wallet connected: ' + accounts[0]);
        walletBtn.innerText = accounts[0].slice(0,6) + '...' + accounts[0].slice(-4);
      } catch (err) {
        alert('Connection rejected.');
      }
    } else {
      alert('MetaMask not detected. Install MetaMask or use EduWallet.');
    }
  });

  const hero = document.querySelector('.hero');
  document.addEventListener('mousemove', (e) => {
    const x = (e.clientX - window.innerWidth / 2) / 60;
    const y = (e.clientY - window.innerHeight / 2) / 60;
    hero.style.transform = `translate(${x}px, ${y}px)`;
  });
});
