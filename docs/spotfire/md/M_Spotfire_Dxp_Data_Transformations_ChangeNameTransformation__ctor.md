# ChangeNameTransformation Constructor

| ChangeNameTransformation Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[ChangeNameTransformation](T_Spotfire_Dxp_Data_Transformations_ChangeNameTransformation.md)class.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ChangeNameTransformation( IEnumerable<DataColumnSignature> columnsToRename, string columnNameExpression )
```

##### Parameters
columnsToRenameType:System.Collections.GenericIEnumerable[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)The columns that should be renamed.columnNameExpressionType:SystemStringThe expression (using[ColumnNameSymbol](P_Spotfire_Dxp_Data_Transformations_ExpressionTransformation_ColumnNameSymbol.md)) or name to use when naming columns.
## Examples

---

```csharp
var changeNameTransformations = new ChangeNameTransformation(columns, "Upper([%C])");
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ChangeNameTransformation Class](T_Spotfire_Dxp_Data_Transformations_ChangeNameTransformation.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)