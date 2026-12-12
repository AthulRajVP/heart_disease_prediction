function predict(){
    let name=document.getElementById("name").value;
    let age=Number(document.getElementById("age").value);
    let sex=Number(document.getElementById("sex").value);
    let cp=Number(document.getElementById("cp").value);
    let trestbps=Number(document.getElementById("trestbps").value);
    let chol=Number(document.getElementById("chol").value);
    let fbs=Number(document.getElementById("fbs").value);
    let restecg=Number(document.getElementById("restecg").value);
    let thalach=Number(document.getElementById("thalach").value);
    let exang=Number(document.getElementById("exang").value);
    let oldpeak=Number(document.getElementById("oldpeak").value);
    let slope=Number(document.getElementById("slope").value);
    let ca=Number(document.getElementById("ca").value);
    let thal=Number(document.getElementById("thal").value);

    fetch("http://127.0.0.1:8000/predict",{method:"post",headers:{'Content-Type': 'application/json'},
         body: JSON.stringify({
            age:age,
            sex:sex,
            cp:cp,
            trestbps:trestbps,
            chol:chol,
            fbs:fbs,
            restecg:restecg,
            thalach:thalach,
            exang:exang,
            oldpeak:oldpeak,
            slope:slope,
            ca:ca,
            thal:thal
        })})

        //recieve the response
         .then(response => {
            if (!response.ok){
                throw new Error('network response was not ok'+response.status);
            }
            return response.json();
         })
         //display the prediction
         .then(data => {
            document.getElementById("result").innerText = name + "your heart disease prediction is:" +data.message;
            console.log(data);
         })
         .catch(error => {
            console.log("There was a problem with the fetch operation:",error);
            document.getElementById("result").innerText="something went wrong:"+error.message;
         });
        
}