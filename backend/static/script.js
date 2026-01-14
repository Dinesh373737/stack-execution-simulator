let steps = []
let index = 0

async function run(){
    document.getElementById("stack").innerHTML=""
    document.getElementById("log").innerHTML=""
    index = 0

    let code = document.getElementById("code").value

    let res = await fetch("/run",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({code})
    })

    steps = await res.json()
    nextStep()
}

function nextStep(){
    if(index >= steps.length) return

    let step = steps[index++]

    if(step.type === "push"){
        addSlot("FRAME: " + step.func)
    }
    else{
        let slot = step.slot
        addSlot(slot[0] + " : " + slot[1])
        document.getElementById("log").innerHTML +=
            `Popped ${slot[0]} ${slot[1]} from ${step.func}<br>`
    }

    setTimeout(nextStep, 700)
}

function addSlot(text){
    let d = document.createElement("div")
    d.className = "stackSlot"
    d.innerText = text
    document.getElementById("stack").appendChild(d)
}

function autoPop(){
    document.getElementById("stack").innerHTML=""
    document.getElementById("log").innerHTML += "<b>Stack cleared</b><br>"
}
