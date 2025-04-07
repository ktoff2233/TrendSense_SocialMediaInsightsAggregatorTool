import React, { useState, useRef } from 'react';
import { FiPaperclip } from 'react-icons/fi';
import '../styles/ChatAssistant.css';
import ReactMarkdown from 'react-markdown'

const ChatAssistant = () => {
  const chatWrapperRef = useRef(null);
  const [chatInput, setChatInput] = useState('');
  const [chatMessages, setChatMessages] = useState([]);
  const [attachedFile, setAttachedFile] = useState(null);
  const [trendId, setTrendId] = useState('');

  const handleMouseDown = (e, direction) => {
    const wrapper = chatWrapperRef.current;
    const startX = e.clientX;
    const startY = e.clientY;
    const startWidth = wrapper.offsetWidth;
    const startHeight = wrapper.offsetHeight;
    const startTop = wrapper.offsetTop;
    const startLeft = wrapper.offsetLeft;

    const onMouseMove = (e) => {
      const dx = e.clientX - startX;
      const dy = e.clientY - startY;

      if (direction === 'bottom-right') {
        wrapper.style.width = `${startWidth + dx}px`;
        wrapper.style.height = `${startHeight + dy}px`;
      } else if (direction === 'bottom-left') {
        wrapper.style.width = `${startWidth - dx}px`;
        wrapper.style.height = `${startHeight + dy}px`;
        wrapper.style.left = `${startLeft + dx}px`;
      } else if (direction === 'top-right') {
        wrapper.style.width = `${startWidth + dx}px`;
        wrapper.style.height = `${startHeight - dy}px`;
        wrapper.style.top = `${startTop + dy}px`;
      } else if (direction === 'top-left') {
        wrapper.style.width = `${startWidth - dx}px`;
        wrapper.style.height = `${startHeight - dy}px`;
        wrapper.style.top = `${startTop + dy}px`;
        wrapper.style.left = `${startLeft + dx}px`;
      }
    };

    const onMouseUp = () => {
      window.removeEventListener('mousemove', onMouseMove);
      window.removeEventListener('mouseup', onMouseUp);
    };

    window.addEventListener('mousemove', onMouseMove);
    window.addEventListener('mouseup', onMouseUp);
  };

  const handleSendMessage = async () => {
    if (chatInput.trim() === '' && !attachedFile) return;

    // Show user message
    if (chatInput.trim()) {
      setChatMessages(prev => [...prev, { sender: 'user', text: chatInput }]);

      try {
        const res = await fetch(`http://localhost:8000/chat?msg=${encodeURIComponent(chatInput)}`);
        const data = await res.json();
        // console.log("Backend returned:", data);

        setChatMessages(prev => [...prev, {sender: 'ai', text: data.response || "No response."}]);
      } catch (error) {
        setChatMessages(prev => [...prev, {sender: 'ai', text: 'Failed to reach backend'}]);
        console.error("Chat fetch error:",error);
      }
    }

    // Show attached file name
    if (attachedFile) {
      setChatMessages(prev => [...prev, { sender: 'user', text: `📎 Attached: ${attachedFile.name}` }]);
      setAttachedFile(null);
    }

    setChatInput('');

    // Simulate AI reply

    // setTimeout(() => {
    //   setChatMessages(prev => [...prev, { sender: 'ai', text: 'Thanks for your message!' }]);
    // }, 500);
  };

  const clearChat = async () => {
    setChatMessages([]);
    setAttachedFile(null);

    try{
      await fetch("http://localhost:8000/init_chat")
      console.log("Chat history reset");
    }
    catch (error){
      console.error("Failed to reset chat:", error);
    }
  };
    const handleTrendIdSubmit = () =>{
      if (!trendId.trim()) return;

      const newMessage = {
        sender : 'user',
        text : `Trend Id Submitted ${trendId}`
      };
      setChatMessages(prev => [...prev, newMessage]);
      setTrendId('');
    }




  return (
    <div className="chat-wrapper" ref={chatWrapperRef}>
      <div className='resize-handle top-left' onMouseDown={(e) => handleMouseDown(e, 'top-left')} />
      <div className="resize-handle top-right" onMouseDown={(e) => handleMouseDown(e, 'top-right')} />
      <div className="resize-handle bottom-left" onMouseDown={(e) => handleMouseDown(e, 'bottom-left')} />
      <div className="resize-handle bottom-right" onMouseDown={(e) => handleMouseDown(e, 'bottom-right')} />

      <div className="chat-box">
        <div className="chat-header">
          AI Assistant
          <div className='trend-input'>
            <input type="text" 
            placeholder='Paste trend-id here...' 
            value={trendId}
            onChange={(e) => setTrendId(e.target.value)}
            />
            <button className='trend-submit' onClick={handleTrendIdSubmit}>Send</button>
          </div>
          <button className="clear-btn" onClick={clearChat}>Clear</button>
        </div>

        <div className="chat-body">
          {chatMessages.map((msg, index) => (
            <div key={index} className={msg.sender === 'user' ? 'user-msg' : 'ai-msg'}>
              <ReactMarkdown>{msg.text}</ReactMarkdown>
            </div>
          ))}
        </div>

        <div className="chat-input-area">
          {attachedFile && (
            <div className="file-preview">
              <span className="file-name">{attachedFile.name}</span>
              <button className="remove-file" onClick={() => setAttachedFile(null)}>×</button>
            </div>
          )}
          <label className="attach-button">
            <span className='tooltip'>Attach a file</span>
            <FiPaperclip className='paperclip' size={20} />
            <input
              type="file"
              style={{ display: 'none' }}
              onChange={(e) => {
                if (e.target.files.length > 0) {
                  setAttachedFile(e.target.files[0]);
                }
              }}
            />
          </label>
          <input
            type="text"
            value={chatInput}
            onChange={(e) => setChatInput(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === 'Enter') {
                e.preventDefault();
                handleSendMessage();
              }
            }}
            placeholder="Ask me anything..."
          />
          <button onClick={handleSendMessage}>Send</button>
        </div>
      </div>
    </div>
  );
};

export default ChatAssistant;
