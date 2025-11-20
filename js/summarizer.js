// ============================================
// Summarizer Functionality
// ============================================

const API_BASE_URL = 'http://localhost:8000/api'; // Change to your backend URL

// DOM Elements
const textInput = document.getElementById('textInput');
const fileInput = document.getElementById('fileInput');
const fileUploadArea = document.getElementById('fileUploadArea');
const fileInfo = document.getElementById('fileInfo');
const fileName = document.getElementById('fileName');
const fileRemove = document.getElementById('fileRemove');
const wordCount = document.getElementById('wordCount');
const charCount = document.getElementById('charCount');
const summaryLength = document.getElementById('summaryLength');
const language = document.getElementById('language');
const cnnMode = document.getElementById('cnnMode');
const summarizeBtn = document.getElementById('summarizeBtn');
const outputContent = document.getElementById('outputContent');
const outputMetrics = document.getElementById('outputMetrics');
const loadingOverlay = document.getElementById('loadingOverlay');
const loadingStatus = document.getElementById('loadingStatus');
const downloadPdf = document.getElementById('downloadPdf');
const downloadTxt = document.getElementById('downloadTxt');
const resummarizeBtn = document.getElementById('resummarizeBtn');

let currentSummary = '';
let currentOriginalText = '';

// ============================================
// Word/Character Counter
// ============================================
if (textInput) {
    textInput.addEventListener('input', () => {
        const text = textInput.value;
        const words = text.trim().split(/\s+/).filter(word => word.length > 0);
        const chars = text.length;
        
        if (wordCount) wordCount.textContent = `${words.length} words`;
        if (charCount) charCount.textContent = `${chars} characters`;
        
        currentOriginalText = text;
    });
}

// ============================================
// File Upload Handling
// ============================================
if (fileUploadArea && fileInput) {
    // Click to upload
    fileUploadArea.addEventListener('click', () => {
        fileInput.click();
    });
    
    // Drag and drop
    fileUploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        fileUploadArea.style.borderColor = 'var(--accent-blue)';
        fileUploadArea.style.background = 'var(--bg-glass)';
    });
    
    fileUploadArea.addEventListener('dragleave', () => {
        fileUploadArea.style.borderColor = 'var(--border-color)';
        fileUploadArea.style.background = 'var(--bg-secondary)';
    });
    
    fileUploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        fileUploadArea.style.borderColor = 'var(--border-color)';
        fileUploadArea.style.background = 'var(--bg-secondary)';
        
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            handleFileSelect(files[0]);
        }
    });
    
    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length > 0) {
            handleFileSelect(e.target.files[0]);
        }
    });
}

function handleFileSelect(file) {
    // Validate file type
    const validTypes = ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'text/plain'];
    if (!validTypes.includes(file.type)) {
        alert('Please upload a PDF, DOCX, or TXT file.');
        return;
    }
    
    // Validate file size (10MB)
    if (file.size > 10 * 1024 * 1024) {
        alert('File size must be less than 10MB.');
        return;
    }
    
    // Show file info
    if (fileName) fileName.textContent = file.name;
    if (fileInfo) fileInfo.style.display = 'block';
    if (fileUploadArea) fileUploadArea.style.display = 'none';
}

if (fileRemove) {
    fileRemove.addEventListener('click', () => {
        if (fileInput) fileInput.value = '';
        if (fileInfo) fileInfo.style.display = 'none';
        if (fileUploadArea) fileUploadArea.style.display = 'block';
    });
}

// ============================================
// Summarization Function
// ============================================
async function generateSummary() {
    // Validate input
    const text = textInput?.value.trim();
    const file = fileInput?.files[0];
    
    if (!text && !file) {
        alert('Please enter text or upload a file.');
        return;
    }
    
    if (text && text.split(/\s+/).length < 50) {
        alert('Please enter at least 50 words for summarization.');
        return;
    }
    
    // Show loading overlay
    if (loadingOverlay) {
        loadingOverlay.style.display = 'flex';
        updateLoadingStatus('Preparing document...');
    }
    
    try {
        const formData = new FormData();
        
        if (file) {
            formData.append('file', file);
        } else if (text) {
            formData.append('text', text);
        }
        
        formData.append('length', summaryLength?.value || 'medium');
        formData.append('language', language?.value || 'en');
        formData.append('cnn_mode', cnnMode?.checked ? 'true' : 'false');
        
        updateLoadingStatus('Processing with AI models...');
        
        // Call API
        const response = await fetch(`${API_BASE_URL}/summarize`, {
            method: 'POST',
            body: formData
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        updateLoadingStatus('Generating summary...');
        
        const data = await response.json();
        
        // Display summary
        displaySummary(data.summary, data.metrics, data.original_length);
        
    } catch (error) {
        console.error('Error:', error);
        
        // Fallback: Show demo summary for development
        if (loadingOverlay) loadingOverlay.style.display = 'none';
        
        const demoSummary = generateDemoSummary(text || 'This is a demo document for testing the summarizer functionality.');
        displaySummary(demoSummary, {
            rouge1: 0.45,
            rouge2: 0.22,
            bertscore: 0.92,
            compression: 0.5
        }, (text || '').length);
        
        alert('Using demo mode. Connect to backend API for full functionality.');
    } finally {
        if (loadingOverlay) loadingOverlay.style.display = 'none';
    }
}

function generateDemoSummary(text) {
    // Simple demo summarization (first 30% of sentences)
    const sentences = text.split(/[.!?]+/).filter(s => s.trim().length > 0);
    const summaryLength = Math.max(1, Math.floor(sentences.length * 0.3));
    return sentences.slice(0, summaryLength).join('. ') + '.';
}

function updateLoadingStatus(status) {
    if (loadingStatus) {
        loadingStatus.textContent = status;
    }
}

function displaySummary(summary, metrics, originalLength) {
    currentSummary = summary;
    
    // Display summary text
    if (outputContent) {
        outputContent.innerHTML = `
            <div class="summary-text">${highlightKeyTerms(summary)}</div>
        `;
    }
    
    // Display metrics
    if (outputMetrics && metrics) {
        outputMetrics.style.display = 'grid';
        if (document.getElementById('rouge1')) {
            document.getElementById('rouge1').textContent = (metrics.rouge1 * 100).toFixed(1) + '%';
        }
        if (document.getElementById('rouge2')) {
            document.getElementById('rouge2').textContent = (metrics.rouge2 * 100).toFixed(1) + '%';
        }
        if (document.getElementById('bertscore')) {
            document.getElementById('bertscore').textContent = (metrics.bertscore * 100).toFixed(1) + '%';
        }
        if (document.getElementById('compression')) {
            const compression = originalLength ? ((1 - summary.length / originalLength) * 100).toFixed(1) : '50.0';
            document.getElementById('compression').textContent = compression + '%';
        }
    }
    
    // Scroll to output
    outputContent?.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function highlightKeyTerms(text) {
    // Simple keyword highlighting (common important words)
    const keywords = ['important', 'key', 'main', 'significant', 'essential', 'critical', 'primary', 'fundamental'];
    let highlighted = text;
    
    keywords.forEach(keyword => {
        const regex = new RegExp(`\\b${keyword}\\b`, 'gi');
        highlighted = highlighted.replace(regex, `<span class="highlight">${keyword}</span>`);
    });
    
    return highlighted;
}

// ============================================
// Download Functions
// ============================================
function downloadAsPDF() {
    if (!currentSummary) {
        alert('No summary available to download.');
        return;
    }
    
    // For demo: Create a simple text download
    // In production, use a library like jsPDF or call backend
    downloadAsTXT();
    alert('PDF download requires backend integration. TXT file downloaded instead.');
}

function downloadAsTXT() {
    if (!currentSummary) {
        alert('No summary available to download.');
        return;
    }
    
    const blob = new Blob([currentSummary], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `summary_${Date.now()}.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

// ============================================
// Event Listeners
// ============================================
if (summarizeBtn) {
    summarizeBtn.addEventListener('click', generateSummary);
}

if (downloadPdf) {
    downloadPdf.addEventListener('click', downloadAsPDF);
}

if (downloadTxt) {
    downloadTxt.addEventListener('click', downloadAsTXT);
}

if (resummarizeBtn) {
    resummarizeBtn.addEventListener('click', () => {
        if (cnnMode) cnnMode.checked = true;
        generateSummary();
    });
}

// Allow Enter key in textarea (Shift+Enter for new line)
if (textInput) {
    textInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && e.ctrlKey) {
            generateSummary();
        }
    });
}

