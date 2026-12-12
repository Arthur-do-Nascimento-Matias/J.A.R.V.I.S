import '../chat/Chat.css'
import setamic from '../../assets/setamic.png'
import microfone from '../../assets/microfone.png'
import seta from '../../assets/seta.png'
import clip from '../../assets/clip.png'
import { useState, useRef, useEffect } from 'react'
import { submit } from '../response/Response'
import { toggleMicApertar, toggleMicAberto } from '../microphone/micInput'

function Chat({ setModeloDeIA, modeloDeIA, player, toastRef, pergunta, setPergunta, resposta, chatRef }) {

    const [tipoMicrofone, setTipoMicrofone] = useState('apertar')
    const [menuTrocarModoMic, setMenuTrocarModoMic] = useState("fechado")
    const [trocarModoMicMenu, setTrocarModoMicMenu] = useState("fechado")
    const refMenuTrocarModoMic = useRef("")
    const refSetamic = useRef("")

    /*Função responsável por permitir que perguntas sejam enviadas ao clicar enter*/
    const handleKeyPress = (event, pergunta, setPergunta, modeloDeIA, player, chatRef, toastRef) => {
    if(event.key == 'Enter') {
        event.preventDefault()
        submit(pergunta, setPergunta, modeloDeIA, player, chatRef, toastRef)
    }
    }

    function trocarModoMic() {
        if (trocarModoMicMenu == "fechado") {
            refSetamic.current.style.transform = 'rotate(180deg)';
            setTrocarModoMicMenu("aberto")
            setMenuTrocarModoMic("aberto")
            refMenuTrocarModoMic.current.style.opacity = '1'
            refMenuTrocarModoMic.current.style.pointerEvents = 'auto';
            refMenuTrocarModoMic.current.style.visibility = 'visible';
        }
        else {
            refSetamic.current.style.transform = 'rotate(0deg)';
            setTrocarModoMicMenu("fechado")
            setMenuTrocarModoMic("fechado")
            refMenuTrocarModoMic.current.style.opacity = '0'
            refMenuTrocarModoMic.current.style.pointerEvents = 'none';
            refMenuTrocarModoMic.current.style.visibility = 'hidden';
        }
    }

    useEffect(() => {
      if(tipoMicrofone == 'aberto'){
            toggleMicAberto(tipoMicrofone, setPergunta, modeloDeIA, player, chatRef, toastRef)
          }
       }, [tipoMicrofone])

    return(
        <>
         <div className="home">
            <div className="enviarPergunta">
                <button id='setamic' 
                    onClick={trocarModoMic}
                >
                    <img 
                        src={setamic} 
                        ref={refSetamic} 
                        alt=""
                        draggable="false"
                    />
                </button>
                <div 
                    className='trocarMicMenu' 
                    ref={refMenuTrocarModoMic}
                    onClick={e => e.stopPropagation()}
                >
                <p>
                    Modo de microfone: 
                </p>

                <select 
                    className='tipoMicrofone' 
                    name="tipoMicrofone" 
                    id="tipoMicrofone" 
                    value={tipoMicrofone} 
                    onChange={e => {setTipoMicrofone(e.target.value)}}
                >
                    <option 
                        value="apertar"
                    >
                        Aperte para falar
                    </option>
                    <option 
                        value="aberto"
                    >
                        Aberto
                    </option>
            </select>

            </div>

                <button 
                    id="microfone" 
                    onClick={() => {
                        toggleMicApertar(
                            tipoMicrofone, 
                            setPergunta, 
                            modeloDeIA, 
                            player, 
                            chatRef, 
                            toastRef
                        )}}>
                            <img 
                                src={microfone} 
                                alt="" 
                                draggable="false" 
                                id="mic" />
                            </button>
                <textarea 
                    id="pergunta" 
                    rows="3" 
                    cols="50" 
                    placeholder="Digite aqui..." 
                    onKeyDown={e => {
                        handleKeyPress(
                            e, 
                            pergunta, 
                            setPergunta, 
                            modeloDeIA, 
                            player, 
                            chatRef, 
                            toastRef
                      )}} 
                    value={pergunta} 
                    onChange={e => {
                        setPergunta(
                            e.target.value
                        )}}>
                    </textarea>
                    <br />
                <button 
                    id="arquivo" 
                    onClick={() => alert('Não ta pronto')}
                >
                <img 
                    src={clip} 
                    alt="" 
                    draggable="false" 
                />
                </button>
                <button 
                    id="enviar" 
                    onClick={() => {
                        submit(
                            pergunta, 
                            setPergunta, 
                            modeloDeIA, 
                            player, 
                            chatRef, 
                            toastRef
                        )}}>
                <img 
                    src={seta} 
                    alt="" 
                    draggable="false" />
                </button>
            </div>
          </div>
    
    <div id="chat" ref={chatRef}></div>
    </>
    )
}

export default Chat
