import React, { useState, useRef, useEffect } from 'react';
import { FiPaperclip } from 'react-icons/fi';
import '../styles/ChatAssistant.css';
import ReactMarkdown from 'react-markdown'
import {useNavigate} from 'react-router-dom'

const ChatAssistant = () => {
  const chatWrapperRef = useRef(null);
  const [chatInput, setChatInput] = useState('');
  const [chatMessages, setChatMessages] = useState([]);
  const [attachedFile, setAttachedFile] = useState(null);
  const [trendId, setTrendId] = useState('');
  const [loading, setLoading] = useState(false);


  // chat now autoscrolls to the bottom when input or response is long 
  useEffect(() => {
    const chatBody = document.querySelector('.chat-body');
    if (chatBody) {
      chatBody.scrollTo({
        top: chatBody.scrollHeight,
        behavior: 'smooth',
      });
    }
  }, [chatMessages]);
  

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


  const handlePaste = async () => {
    try {
      const clipboardText = await navigator.clipboard.readText();
      setTrendId(clipboardText);
    } catch (err) {
      console.error('Failed to read clipboard contents: ', err);
    }
  };

  const handleSendMessage = async () => {
    if (chatInput.trim() === '' && !attachedFile && !trendId.trim()) return;
    let send_msg = ''
    if (chatInput.trim()) {
      send_msg += `\n${chatInput}\n`;
    }
    if (trendId.trim()&& Number.isInteger(Number(trendId.trim()))){
      send_msg += await handleTrendIdSubmit();
    }

    // Show attached file name
    if (attachedFile) {
      send_msg += `\n📎 Attached: ${attachedFile.name}`;
      setAttachedFile(null);
    }

    if (send_msg.trim()) {
      setChatMessages(prev => [...prev, {sender: 'user', text: send_msg}]);
      handleChatInput(send_msg);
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
  const handleTrendIdSubmit = async () =>{
      // const newMessage = {
      //   sender : 'user',
      //   text : `Trend Data submitted: ${data}`
      // };
      // setChatMessages(prev => [...prev, newMessage]);
      // setTrendId('');
      if (!trendId.trim()) return;
        try{
          let url = `http://localhost:8000/get_trend_data_by_id/?trend_id=${trendId}`
          const response = await fetch(url);

          if (!response.ok) {
            const errorText = await response.text(); // Get error details
            throw new Error(`Failed to fetch trends: ${errorText}`);
          }

          const data = await response.json();
          let trendInfo = ``;
          if (data){
            trendInfo = `Trend name: ${data["trend_name"]}, Summary: ${data["summary"]}, Opportunity: ${data["opportunity"]}, Risk: ${data["risk"]}, Sentiment: ${data["sentiment"]}, Branding Strategy: ${data["branding_strategy"]}, Categories: ${data["categories"]}, Safety Categories: ${data["safety_categories"]}, Urls: ${data["urls"]}`;
          }
          setTrendId('');
          return trendInfo
        } catch (error) {
          console.error('Error fetching trend:', error);
          return 'Error fetching Trend'
        }



    };
  const handleChatInput = async (user_msg) =>{
    if (user_msg.trim()) {
      setLoading(true); // start loading

      try {
        const res = await fetch(`http://localhost:8000/chat?msg=${encodeURIComponent(user_msg)}`);
        const data = await res.json();
        // console.log("Backend returned:", data);
        setChatMessages(prev => [...prev, {sender: 'ai', text: data.response || "No response."}]);

      } catch (error) {

        console.error("Chat fetch error:",error);
        setChatMessages(prev => [...prev, {sender: 'ai', text: 'Failed to reach backend'}]);return 'Failed to reach backend';
      } finally{
        setLoading(false)
      }
    }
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

          <button className="clear-btn" onClick={clearChat}>Clear</button>
        </div>

        <div className="chat-body">
          {chatMessages.map((msg, index) => (
            <div key={index} className={msg.sender === 'user' ? 'user-msg' : 'ai-msg'}>
              <ReactMarkdown>{msg.text}</ReactMarkdown>
            </div>
          ))}

        {loading && (
          <div className="ai-msg loading">
            <div className="dots">
            <span></span>
            <span></span>
            <span></span>
          </div>
        </div>
        )}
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
            <FiPaperclip className='paperclip' size={20}/>
            <input
                type="file"
                style={{display: 'none'}}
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
          {/*<input*/}
          {/*    type="text"*/}
          {/*    className="trend-id-input"*/}
          {/*    placeholder="Trend ID (optional)"*/}
          {/*    value={trendId}*/}
          {/*    onChange={(e) => setTrendId(e.target.value)}*/}
          {/*/>*/}
          <button onClick={handlePaste} className="paste-btn">Paste trend</button>
          <button onClick={handleSendMessage}>Send</button>
        </div>
      </div>
    </div>
  );
};

export default ChatAssistant;
