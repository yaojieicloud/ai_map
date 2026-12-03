# Spotfire.Dxp.Data.Expressions Namespace

| Spotfire.Dxp.Data.Expressions Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Data.Expressionsnamespace contains classes for creating and manipulating column expressions.
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [AbstractExpression](T_Spotfire_Dxp_Data_Expressions_AbstractExpression.md) | This class is intended as an abstract base class for parsed expression. It contains information about dependencies, errrors, and the original string reprsentation of the expression. That is, the expression without pre-processor variable substitutions. |
|   | [ColumnExpression](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md) | This is a handle to a column expression. This class is created by the factory methods Create(String), and can be used to retrieve information about the components of the column expression. |
|   | [ExpressionUtilities](T_Spotfire_Dxp_Data_Expressions_ExpressionUtilities.md) | Utilities for escaping and unescaping sting literals and names to be used in expressions. |
