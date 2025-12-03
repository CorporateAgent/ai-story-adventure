// Game state
let gameState = {
    sessionId: null,
    turn: 1,
    isComplete: false
};

// DOM elements
const startScreen = document.getElementById('startScreen');
const gameScreen = document.getElementById('gameScreen');
const startBtn = document.getElementById('startBtn');
const storyPrompt = document.getElementById('storyPrompt');
const gameTitle = document.getElementById('gameTitle');
const currentTurn = document.getElementById('currentTurn');
const sceneImage = document.getElementById('sceneImage');
const imageLoader = document.getElementById('imageLoader');
const narrativeText = document.getElementById('narrativeText');
const choicesContainer = document.getElementById('choicesContainer');
const endContent = document.getElementById('endContent');
const loadingOverlay = document.getElementById('loadingOverlay');
const loadingText = document.getElementById('loadingText');
const restartBtn = document.getElementById('restartBtn');

// Event listeners
startBtn.addEventListener('click', startGame);
restartBtn.addEventListener('click', () => {
    location.reload();
});

// Start new game
async function startGame() {
    const prompt = storyPrompt.value.trim();

    if (!prompt) {
        alert('Please enter a story prompt!');
        return;
    }

    startBtn.disabled = true;
    startBtn.textContent = 'Generating...';

    try {
        const response = await fetch('/api/start', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ prompt })
        });

        if (!response.ok) {
            throw new Error('Failed to start game');
        }

        const data = await response.json();

        // Store session ID
        gameState.sessionId = data.session_id;
        gameState.turn = data.turn;
        gameState.isComplete = data.is_complete;

        // Update UI with game data
        gameTitle.textContent = data.title;
        updateGameState(data);

        // Switch to game screen
        startScreen.classList.remove('active');
        gameScreen.classList.add('active');

    } catch (error) {
        console.error('Error starting game:', error);
        alert('Failed to start game. Please check your API key and try again.');
        startBtn.disabled = false;
        startBtn.textContent = 'Begin Adventure';
    }
}

// Make choice
async function makeChoice(choiceIndex) {
    // Disable all choice buttons
    const choiceBtns = document.querySelectorAll('.choice-btn');
    choiceBtns.forEach(btn => btn.disabled = true);

    // Show loading
    showLoading('Loading next scene...');

    try {
        const response = await fetch('/api/choose', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_id: gameState.sessionId,
                choice_index: choiceIndex
            })
        });

        if (!response.ok) {
            throw new Error('Failed to process choice');
        }

        const data = await response.json();

        // Update game state
        gameState.turn = data.turn;
        gameState.isComplete = data.is_complete;

        updateGameState(data);

    } catch (error) {
        console.error('Error making choice:', error);
        alert('Failed to process choice. Please try again.');
        choiceBtns.forEach(btn => btn.disabled = false);
    } finally {
        hideLoading();
    }
}

// Update game state UI
function updateGameState(data) {
    // Update turn counter
    currentTurn.textContent = data.turn;

    // Update narrative
    narrativeText.textContent = data.narrative;

    // Update image
    updateImage(data.image_url);

    // Update choices or show end screen
    if (data.is_complete) {
        choicesContainer.style.display = 'none';
        endContent.style.display = 'block';
    } else {
        choicesContainer.style.display = 'flex';
        endContent.style.display = 'none';
        updateChoices(data.choices);
    }
}

// Update image
function updateImage(imageUrl) {
    // Show loader
    imageLoader.classList.remove('hidden');
    sceneImage.classList.remove('loaded');

    // Load new image
    const img = new Image();
    img.onload = () => {
        sceneImage.src = imageUrl;
        sceneImage.classList.add('loaded');
        imageLoader.classList.add('hidden');
    };
    img.onerror = () => {
        console.error('Failed to load image');
        imageLoader.classList.add('hidden');
        sceneImage.src = 'https://via.placeholder.com/1024x1024.png?text=Image+Failed';
        sceneImage.classList.add('loaded');
    };
    img.src = imageUrl;
}

// Update choices
function updateChoices(choices) {
    const choiceBtns = document.querySelectorAll('.choice-btn');

    choices.forEach((choiceText, index) => {
        if (choiceBtns[index]) {
            choiceBtns[index].textContent = choiceText;
            choiceBtns[index].style.display = 'block';
            choiceBtns[index].disabled = false;
            choiceBtns[index].onclick = () => makeChoice(index);
        }
    });

    // Hide unused buttons
    for (let i = choices.length; i < choiceBtns.length; i++) {
        choiceBtns[i].style.display = 'none';
    }
}

// Loading overlay
function showLoading(text = 'Loading...') {
    loadingText.textContent = text;
    loadingOverlay.classList.remove('hidden');
}

function hideLoading() {
    loadingOverlay.classList.add('hidden');
}
