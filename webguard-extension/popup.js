document.getElementById('update').addEventListener('click', () => {
    fetch('http://127.0.0.1:5000/blocked_words?user_id=1') // Ganti dengan URL yang sesuai
      .then(response => response.json())
      .then(data => {
        chrome.storage.sync.set({ blockedWords: data.blocked_words }, () => {
          console.log("Blocked words updated from server.");
          alert("Blocked words have been updated!");
        });
      });
  });
  