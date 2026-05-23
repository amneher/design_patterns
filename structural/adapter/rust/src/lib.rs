pub struct AdapterExample;

impl AdapterExample {
    pub fn describe(&self) -> String {
        "adapter (structural) in Rust".to_string()
    }
}

#[cfg(test)]
mod tests {
    use super::AdapterExample;

    #[test]
    fn describe_contains_pattern_and_language() {
        let example = AdapterExample;
        let value = example.describe();
        assert!(value.contains("adapter"));
        assert!(value.contains("Rust"));
    }
}
