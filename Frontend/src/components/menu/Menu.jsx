import { useState, useRef, useEffect } from 'react'
import '../menu/Menu.css'
import '../../components/microphone/micInput'
import { toggleMicAberto } from '../../components/microphone/micInput'

function Menu({ setModeloDeIA, modeloDeIA, player, toastRef, pergunta, setPergunta, resposta, chatRef }) {

    const menuRef = useRef(null)
    const refCirculoReator = useRef(null)
    const circuloDeDentro = useRef(null)
    const refBarra = useRef(null)

    function abrirMenu( menuRef, refCirculoReator, refBarra ) {
        menuRef.current.classList.toggle('ativo')
        refCirculoReator.current.classList.toggle('ativo')
        refBarra.current.classList.toggle('ativo')
    }
    
    return(
    <>
        <div className='pulso'>
            <div className="circuloDeFora" onClick={() => abrirMenu(menuRef, refCirculoReator, refBarra)} ref={refCirculoReator}>
            <div className="circuloDeDentro" ref={circuloDeDentro}></div>
            <div className="barraCirculo" ref={refBarra}></div>
        </div>
        </div>
        <div className="menu" ref={menuRef}>
            <nav>    
    

            <audio id="player" ref={player} controls></audio>
    
            </nav>
        </div>
        </>
    )
}

export default Menu
