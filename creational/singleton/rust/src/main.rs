use singleton::SingletonExample;

fn main() {
    let example = SingletonExample;
    println!("{}", example.describe());
}
