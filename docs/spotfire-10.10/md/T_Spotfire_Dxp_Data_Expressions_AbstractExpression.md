# AbstractExpression Class

| AbstractExpression Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This class is intended as an abstract base class for parsed expression.

            It contains information about dependencies, errrors, and the original string reprsentation of the expression. That is,

            the expression without pre-processor variable substitutions.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.ExpressionsAbstractExpression[Spotfire.Dxp.Data.ExpressionsColumnExpression](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [NotPersistedAttribute] public abstract class AbstractExpression
```

The AbstractExpression type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)