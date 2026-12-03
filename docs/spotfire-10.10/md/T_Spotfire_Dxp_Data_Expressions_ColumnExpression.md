# ColumnExpression Class

| ColumnExpression Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This is a handle to a column expression. This class

            is created by the factory methods[Create(String)](M_Spotfire_Dxp_Data_Expressions_ColumnExpression_Create.md), and can be used

            to retrieve information about the components of the column 

            expression.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.ExpressionsAbstractExpression](T_Spotfire_Dxp_Data_Expressions_AbstractExpression.md)Spotfire.Dxp.Data.ExpressionsColumnExpressionNamespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [NotPersistedAttribute] public sealed class ColumnExpression : AbstractExpression
```

The ColumnExpression type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Alias](P_Spotfire_Dxp_Data_Expressions_ColumnExpression_Alias.md) | Get the alias (name) of the calculated column if there is an AS part of the column expression. |
|   | [ColumnNames](P_Spotfire_Dxp_Data_Expressions_ColumnExpression_ColumnNames.md) | Get the names of all column names referenced in the expression. |
|   | [ErrorDisplayMessage](P_Spotfire_Dxp_Data_Expressions_ColumnExpression_ErrorDisplayMessage.md) | Get the localized error message if the expression is invalid, null otherwise. |
|   | [ErrorExpression](P_Spotfire_Dxp_Data_Expressions_ColumnExpression_ErrorExpression.md) | Get the expression that could not be parsed if it exists, if the expression is valid then this property is null. |
|   | [ErrorMessage](P_Spotfire_Dxp_Data_Expressions_ColumnExpression_ErrorMessage.md) | Get the error message if the expression is invalid, null otherwise. |
|   | [Expression](P_Spotfire_Dxp_Data_Expressions_ColumnExpression_Expression.md) | Gets the expression as a string. This would exclude any alias (name) statement. |
|   | [HierarchyNames](P_Spotfire_Dxp_Data_Expressions_ColumnExpression_HierarchyNames.md) | Get all hierarchy names referenced in the expression. |
|   | [IsValid](P_Spotfire_Dxp_Data_Expressions_ColumnExpression_IsValid.md) | True if the expression is valid, false otherwise. |
|   | [MethodNames](P_Spotfire_Dxp_Data_Expressions_ColumnExpression_MethodNames.md) | Get the names of all the methods which are referenced in the expression. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Clone](M_Spotfire_Dxp_Data_Expressions_ColumnExpression_Clone.md) | Clone the expression. |
|   | [ContainsAggregationMethod](M_Spotfire_Dxp_Data_Expressions_ColumnExpression_ContainsAggregationMethod.md) | Checks if column expression contains an aggregation method. |
|   | [Create](M_Spotfire_Dxp_Data_Expressions_ColumnExpression_Create.md) | Parse a column expression and return a ColumnExpression. |
|   | [CreateFromPlotExpression](M_Spotfire_Dxp_Data_Expressions_ColumnExpression_CreateFromPlotExpression.md) | Parse a custom expression that can be used on plots and return a list of ColumnExpressions. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [GetExpressionReturnType](M_Spotfire_Dxp_Data_Expressions_ColumnExpression_GetExpressionReturnType.md) | Get the result type for the given expression using the columns in the specified table. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [QualifyNames](M_Spotfire_Dxp_Data_Expressions_ColumnExpression_QualifyNames.md) | Make sure that all column/hierarchy references in the query are fully qualified. |
|   | [RenameColumn](M_Spotfire_Dxp_Data_Expressions_ColumnExpression_RenameColumn.md) | Rename all column references from oldName to newName. |
|   | [RenameHierarchy](M_Spotfire_Dxp_Data_Expressions_ColumnExpression_RenameHierarchy.md) | Rename all hierarchy references from oldName to newName. |
|   | [ToString](M_Spotfire_Dxp_Data_Expressions_ColumnExpression_ToString.md) | Get a string representation of the column expression.(OverridesObjectToString.) |
|   | [Validate](M_Spotfire_Dxp_Data_Expressions_ColumnExpression_Validate.md) | Validates if the column expression is valid in the given DataTable context. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)