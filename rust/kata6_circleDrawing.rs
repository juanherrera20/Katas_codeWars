// Kata 6 Draw to Circle
//The circle consists of spaces, and the character \u2588. Note that this is a complete square of characters, so the 'gaps' are 
// filled with spaces. For instance, the last line of the above ends with the five characters "\u2588     "; there are five spaces at the end.
// All characters whose distance from the center is less than the given radius is defined as 'in the circle', 
// hence the character at that position should be filled with \u2588 rather than spaces. So, for instance, this 
// is a circle of radius 2:


//      ████ █ ████     
//     █████ █ █████    
//   ███████ █ ███████  
//   ███████ █ ███████  
//  ████████ █ ████████ 
// █████████ █ █████████
// █████████ █ █████████
// █████████ █ █████████
// █████████ █ █████████

// █████████ █ █████████

// ███████████████████
// ███████████████████
// ███████████████████
// ███████████████████
//  █████████████████ 
//   ███████████████  
//   ███████████████  
//     ███████████    
//      █████████     

use std::num;

fn circle(radius: i32) -> String {

  if radius == 0 {
    return "\n".to_string()
  } else if radius < 0 {
    return "".to_string()
  }

  println!("Radius: {radius}");

  let centre:i32 = radius - 1;
  println!("Centre en x: {}", centre);
  
  let mut semi_circle:Vec<String> = Vec::new();

  let mut final_string = String::new();

  for row in 0..radius {
    println!("Row number: {row}");

    let mut row_string = String::new();

    for i in 0..radius*2 -1 {
      println!("Valor i: {i}");

      let math_result:f64 = ((centre - i).pow(2) + (centre - row).pow(2)).into() ;
      let distance:f64 = math_result.sqrt();

      println!("Valor math_resul: {math_result}");
      println!("Valor distance: {distance}");

      if distance < radius.into() {
        row_string.push_str("█")
      } else {
        row_string.push_str(" ")
      }

    }
    row_string.push_str("\n");

    final_string.push_str(&row_string);

    semi_circle.push(row_string);

    
  }

  for i in (0..semi_circle.len()-1).rev() {
    println!("Iterable vector {i}");
    final_string.push_str(&semi_circle[i])
  }
  println!("{:?}",&semi_circle);




  
  return final_string
}

fn main() {
  let result = circle(6);
  println!("{}",result)

}

// centro(9,9)
// b(4,0)

// 16 + 81


//   ███████
//  █████████
// ███████████
// ███████████
// ███████████

// ███████████

// ███████████
// ███████████
// ███████████
//  █████████
//   ███████