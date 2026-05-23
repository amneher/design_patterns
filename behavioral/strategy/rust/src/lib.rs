pub struct StrategyExample;

impl StrategyExample {
    pub fn describe(&self) -> String {
        "strategy (behavioral) in Rust".to_string()
    }
}

#[cfg(test)]
mod tests {
    use super::StrategyExample;

    #[test]
    fn describe_contains_pattern_and_language() {
        let example = StrategyExample;
        let value = example.describe();
        assert!(value.contains("strategy"));
        assert!(value.contains("Rust"));
    }
}
