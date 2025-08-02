chrome.runtime.onInstalled.addListener(() => {
    const userId = 1; // Ganti dengan user ID yang sesuai atau dinamis
    const apiUrl = `http://127.0.0.1:5000/blocked_words?user_id=${userId}`;
  
    fetch(apiUrl)
      .then(response => {
        if (!response.ok) {
          throw new Error('Network response was not ok ' + response.statusText);
        }
        return response.json();
      })
      .then(data => {
        chrome.storage.sync.set({ blockedWords: data.blocked_words }, () => {
          console.log("Blocked words updated from server:", data.blocked_words);
        });
      })
      .catch(error => {
        console.error('Error fetching blocked words:', error);
      });
  });
  