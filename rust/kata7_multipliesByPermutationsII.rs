// We have two consecutive integers k1k_1k1​ and k2k_2k2​, where k2=k1+1k_2 = k_1 + 1k2​=k1​+1.

// We need to calculate the lowest strictly positive integer n, such that: the values n⋅k1n \cdot k_1n⋅k1​ and n⋅k2n \cdot k_2n⋅k2​ have the same digits but in different order.

// E.g. # 1:
// k1 = 100
// k2 = 101
// n = 8919
// #Because 8919 * 100 = 891900 
// and      8919 * 101 = 900819

// E.g. # 2:
// k1 = 325
// k2 = 326
// n = 477
// #Because 477 * 325 = 155025
// and      477 * 326 = 155502


fn main() {

    fn find_lowest_int(k: u64) -> u64 {
        let mut n:u64 = 2;

        'principal_loop: loop {
            n += 1;

            let k1: Vec<char> = ((k * n).to_string()).chars().collect();
            let k2: Vec<char> = (((k + 1) * n).to_string()).chars().collect();

            let mut k1_sorted = k1.clone();
            let mut k2_sorted = k2.clone();

            k2_sorted.sort();
            k1_sorted.sort();

            println!("n {}", &n);
            println!("k1: {:?}", k1);
            println!("k2: {:?}", k2);
            println!("k1 sort: {:?}", k1_sorted);
            println!("k2 sort: {:?}", k2_sorted);

            // if n == 2394 {
            //     break 'principal_loop
            // }

            if k1_sorted == k2_sorted {
                for i in 0..k1.len() {
                    if k1[i] != k2[i] {
                        break 'principal_loop;
                    } 
                }
            }

            
        }

        return n;
    }


    // Probar la función que va en code wars
    let k:u64 = 855;
    find_lowest_int(k);



}

