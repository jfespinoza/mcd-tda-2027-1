// Solo se ejecuta al componer el PDF. La publicación vuelve a medir el contenido.
window.ajustar=()=>{
  function check(frame,part){
    return frame.getBoundingClientRect().bottom-part.getBoundingClientRect().bottom;
  }
  for (const parent of document.querySelectorAll('.paper-main')){
    const t=parent.querySelector('.topic');
    if(t){
      const p=t.querySelector('.prompt'),fig=t.querySelector('figure');
      for(const [size,space,gap] of [[11.55,1.47,9],[11.35,1.43,8],[11.1,1.4,7],[10.8,1.38,6],[10.6,1.35,5],[10.4,1.31,4]]){
        t.style.setProperty('--body',size+'pt');
        t.style.setProperty('--spacing',space);
        t.style.setProperty('--gap',gap+'px');
        if(check(t,p)>=-.5)break;
      }
      const blank=t.querySelector('.write-in');
      if(fig){
        fig.style.display='block';
        const area=fig.querySelector('div');
        area.style.height='0px';
        const space=blank.getBoundingClientRect().height;
        const h=Math.min(285,space-4);
        if(h>164 || (fig.querySelector('svg').viewBox.baseVal.width/fig.querySelector('svg').viewBox.baseVal.height>2.8&&h>114)){
          area.style.height=h+'px';
        }else fig.style.display='none';
      }
      if(blank.getBoundingClientRect().height<36)blank.style.background='none';
    }
    if(parent.querySelector('.keys')&&check(parent,parent.lastElementChild)<0)parent.classList.add('skinny');
  }
};
