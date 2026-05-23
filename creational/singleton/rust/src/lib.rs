pub struct SingletonExample;

impl SingletonExample {
    pub fn describe(&self) -> String {
        "singleton (creational) in Rust".to_string()
    }
}

#[cfg(test)]
mod tests {
    use super::SingletonExample;

    #[test]
    fn describe_contains_pattern_and_language() {
        let example = SingletonExample;
        let value = example.describe();
        assert!(value.contains("singleton"));
        assert!(value.contains("Rust"));
    }
}
