
// Best solution, creating my our method gcd
fn gcd(mut a: u32, mut b: u32) -> u32 {
    while b != 0 {
        println!("a: {a}");
        println!("b: {b}");
        let temp = b; // 15
        b = a % b; // 0
        a = temp;  // 15
        
        
    }
    a
}

fn reduce_fraction(fraction: (u32, u32)) -> (u32, u32) {
    let divisor = gcd(fraction.0, fraction.1);
    (fraction.0 / divisor, fraction.1 / divisor)
}

fn main() {
    let t = (45, 120);
    let prueba = reduce_fraction(t);
    println!("{:?} {}", prueba,  45 % 120); // (3, 1)
}



// My solution 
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
}