// Agriculture Advisory App JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Initialize the app
    initializeApp();
});

function initializeApp() {
    // Add smooth scrolling
    addSmoothScrolling();
    
    // Add form validation
    addFormValidation();
    
    // Add loading states
    addLoadingStates();
    
    // Add keyboard shortcuts
    addKeyboardShortcuts();
}

// Show/hide category example questions
function showCategoryQuestions(categoryId) {
    const examplesDiv = document.getElementById(`examples-${categoryId}`);
    const allExamples = document.querySelectorAll('[id^="examples-"]');
    
    // Hide all other examples
    allExamples.forEach(example => {
        if (example.id !== `examples-${categoryId}`) {
            example.style.display = 'none';
        }
    });
    
    // Toggle current category examples
    if (examplesDiv.style.display === 'none') {
        examplesDiv.style.display = 'block';
        examplesDiv.classList.add('fade-in');
    } else {
        examplesDiv.style.display = 'none';
    }
}

// Ask a question programmatically
function askQuestion(question, category = '') {
    const form = document.createElement('form');
    form.method = 'post';
    form.action = '/ask-form';
    form.style.display = 'none';
    
    // Add question input
    const questionInput = document.createElement('input');
    questionInput.type = 'hidden';
    questionInput.name = 'question';
    questionInput.value = question;
    form.appendChild(questionInput);
    
    // Add farmer name input
    const farmerNameInput = document.getElementById('farmer_name');
    if (farmerNameInput) {
        const farmerInput = document.createElement('input');
        farmerInput.type = 'hidden';
        farmerInput.name = 'farmer_name';
        farmerInput.value = farmerNameInput.value || 'Farmer';
        form.appendChild(farmerInput);
    }
    
    // Add category input
    const categoryInput = document.createElement('input');
    categoryInput.type = 'hidden';
    categoryInput.name = 'category';
    categoryInput.value = category;
    form.appendChild(categoryInput);
    
    // Submit form
    document.body.appendChild(form);
    form.submit();
}

// Add smooth scrolling behavior
function addSmoothScrolling() {
    const links = document.querySelectorAll('a[href^="#"]');
    links.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

// Add form validation
function addFormValidation() {
    const forms = document.querySelectorAll('.question-form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const questionInput = form.querySelector('textarea[name="question"]');
            if (questionInput && questionInput.value.trim().length < 10) {
                e.preventDefault();
                showNotification('Please enter a more detailed question (at least 10 characters)', 'warning');
                questionInput.focus();
                return false;
            }
        });
    });
}

// Add loading states to buttons
function addLoadingStates() {
    const buttons = document.querySelectorAll('.ask-btn');
    buttons.forEach(button => {
        button.addEventListener('click', function() {
            const originalText = this.textContent;
            this.innerHTML = '<span class="loading"></span> Processing...';
            this.disabled = true;
            
            // Re-enable after a timeout (in case form submission fails)
            setTimeout(() => {
                this.textContent = originalText;
                this.disabled = false;
            }, 10000);
        });
    });
}

// Add keyboard shortcuts
function addKeyboardShortcuts() {
    document.addEventListener('keydown', function(e) {
        // Ctrl/Cmd + Enter to submit form
        if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
            const activeForm = document.querySelector('.question-form');
            if (activeForm) {
                const submitBtn = activeForm.querySelector('.ask-btn');
                if (submitBtn) {
                    submitBtn.click();
                }
            }
        }
        
        // Escape to clear current category selection
        if (e.key === 'Escape') {
            const allExamples = document.querySelectorAll('[id^="examples-"]');
            allExamples.forEach(example => {
                example.style.display = 'none';
            });
        }
    });
}

// Show notification messages
function showNotification(message, type = 'info') {
    // Remove existing notifications
    const existingNotification = document.querySelector('.notification');
    if (existingNotification) {
        existingNotification.remove();
    }
    
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    
    // Style the notification
    Object.assign(notification.style, {
        position: 'fixed',
        top: '20px',
        right: '20px',
        padding: '15px 20px',
        borderRadius: '8px',
        color: 'white',
        fontWeight: '600',
        fontSize: '14px',
        zIndex: '9999',
        maxWidth: '300px',
        boxShadow: '0 4px 15px rgba(0,0,0,0.2)',
        animation: 'slideInRight 0.3s ease'
    });
    
    // Set background color based on type
    const colors = {
        'info': '#2196F3',
        'success': '#4CAF50',
        'warning': '#FF9800',
        'error': '#F44336'
    };
    notification.style.backgroundColor = colors[type] || colors.info;
    
    // Add to document
    document.body.appendChild(notification);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        if (notification.parentNode) {
            notification.style.animation = 'slideOutRight 0.3s ease';
            setTimeout(() => {
                notification.remove();
            }, 300);
        }
    }, 5000);
    
    // Add click to dismiss
    notification.addEventListener('click', () => {
        notification.remove();
    });
}

// Auto-resize textarea
function autoResizeTextarea(textarea) {
    textarea.style.height = 'auto';
    textarea.style.height = Math.min(textarea.scrollHeight, 200) + 'px';
}

// Initialize textarea auto-resize
document.addEventListener('DOMContentLoaded', function() {
    const textareas = document.querySelectorAll('textarea');
    textareas.forEach(textarea => {
        textarea.addEventListener('input', () => autoResizeTextarea(textarea));
        // Initial resize
        autoResizeTextarea(textarea);
    });
});

// Add CSS animations
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// Search functionality (for future enhancement)
function initializeSearch() {
    const searchInput = document.getElementById('search');
    if (searchInput) {
        let searchTimeout;
        searchInput.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(() => {
                performSearch(this.value);
            }, 300);
        });
    }
}

function performSearch(query) {
    // This would be implemented to search through categories and questions
    console.log('Searching for:', query);
}

// Analytics (placeholder for future implementation)
function trackEvent(eventName, eventData = {}) {
    // This would be implemented to track user interactions
    console.log('Analytics event:', eventName, eventData);
}

// Track page views
window.addEventListener('load', function() {
    trackEvent('page_view', {
        page: window.location.pathname,
        timestamp: new Date().toISOString()
    });
});

// Track question submissions
document.addEventListener('submit', function(e) {
    if (e.target.classList.contains('question-form')) {
        const formData = new FormData(e.target);
        trackEvent('question_submitted', {
            question_length: formData.get('question')?.length || 0,
            category: formData.get('category') || 'auto-detect',
            timestamp: new Date().toISOString()
        });
    }
});
