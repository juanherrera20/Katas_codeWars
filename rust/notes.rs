
fn main() {

    // Ejercicio CodeWars
    fn reduce_fraction(fraction: (u32, u32)) -> (u32, u32) {
        
        let mut result:(u32,u32) = (fraction.0, fraction.1);
        
        // For this task implement gcd trait "great common divisor"
        
        //Tag to First Loop
        'first: loop {
            println!("residuo: {:?}", result);
            let min_number = result.0.min(result.1);
            
            println!("Numero mas pequeño {min_number}");
            
            for i in (1..=min_number/2+1).rev() {
                
                println!("iterable: {i}");
                
                if i == 1 {
                    break 'first
                }
                
                if result.0 % i == 0 && result.1 % i == 0 {
                    result.0 /= i;
                    result.1 /= i;
    
                    break
                }
            }
            
        }
        
        
        println!("fin del programa {}", 45 % 45);
        
        result
    }
    
    let t:(u32,u32) = (60,20);
    let prueba = reduce_fraction(t);
    println!("{prueba:?}")

    
    
    Notas de lectura
    
    let mut number:i32 = -10;  // Tipo Numerico Integer de 32 bits con signo
    let mut caracter: char = 'A';
    let mut string_1 = "Hola";
    
    // println!("{caracter}");
    // println!("{string_1}");

    // caracter = 'B';
    // string_1  = "camassdfsddsfsdafdaf  dfad f afd af a fa af fadfaf";
    
    // println!("{caracter}");
    // println!("{string_1}");

    println!("Hello, world");
    println!("{}", number);
    
    number += 2;
    
    println!("{}", number);
    
    
    // Funciones
    prueba(-300, 'j');
    
    
    // If confition
    if number >= 0 {
        println!("El numero es mayor o igual a cero")
    } else {
        println!("El numero es menor a Cero negativo")
    }
    
    
    // Loops
    // loop {
    //     println!("This message spawn again")
    // }
    
    
    for number in (1..10).rev() {
        println!("{number}!");
    }
    println!("LIFTOFF!!!");
    
    
  
    let mut s = String::from("hello");

    change(& mut s);
    
    fn change(some_string: &mut String) {
        some_string.push_str(", world");
    }
    
    println!("Texto modificado: {s}");
    
    let camila = prueba_todo(16);
    


}

fn prueba_todo(x:u16) -> u16 {

    // Todo es util para evitar errores en funciones o secciones que no se 
    // han implementado, es similar a pass en python
    todo!("En construcción xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
}


fn prueba(x:i16, caracter:char) {
    
    println!("El numero X es: {x}");
    println!("El Caracter: {caracter}");
}