chrome.storage.sync.get("blockedWords", ({ blockedWords }) => {
    if (blockedWords && blockedWords.length > 0) {
      const blockedWordsPattern = blockedWords.map(word => `\\b${word}\\b`).join('|');
      const regex = new RegExp(blockedWordsPattern, 'gi');
  
      const checkAndBlockContent = () => {
        if (window.location.href.match(regex)) {
          document.body.innerHTML = "<h1>RESULT NOT FOUND, THIS WORD IS FORBIDDEN</h1>";
          return;
        }
  
        if (document.body.innerText.match(regex)) {
          document.body.innerHTML = "<h1>RESULT NOT FOUND, THIS WORD IS FORBIDDEN</h1>";
          return;
        }
      };
  
      checkAndBlockContent();
  
      // Monitor changes in the DOM to block dynamically loaded content
      const observer = new MutationObserver((mutations) => {
        mutations.forEach((mutation) => {
          if (mutation.addedNodes) {
            mutation.addedNodes.forEach((node) => {
              if (node.nodeType === 3 && node.nodeValue.match(regex)) {
                document.body.innerHTML = "<h1>RESULT NOT FOUND, THIS WORD IS FORBIDDEN</h1>";
                observer.disconnect();
              } else if (node.nodeType === 1 && node.innerText.match(regex)) {
                document.body.innerHTML = "<h1>RESULT NOT FOUND, THIS WORD IS FORBIDDEN</h1>";
                observer.disconnect();
              }
            });
          }
        });
      });
  
      observer.observe(document.body, {
        childList: true,
        subtree: true,
      });
    }
  });
  