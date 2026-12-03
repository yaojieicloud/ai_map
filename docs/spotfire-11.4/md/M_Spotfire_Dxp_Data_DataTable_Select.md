# DataTableSelect Method

| DataTableSelect Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Returns the rows that matches the where clause expression.

            The expression must be a boolean Spotfire expression.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public RowSelection Select( string whereClause )
```

##### Parameters
whereClauseType:SystemStringA where clause expression.
##### Return Value
Type:[RowSelection](T_Spotfire_Dxp_Data_RowSelection.md)The rows that matches the expression.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [ExpressionException](T_Spotfire_Dxp_Data_Exceptions_ExpressionException.md) | Thrown if the argument is not a valid where clause. |
| InvalidOperationException | Thrown if invoked on a DataView. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)