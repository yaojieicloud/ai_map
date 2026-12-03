# ChangeNameTransformation Constructor

| ChangeNameTransformation Constructor | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[ChangeNameTransformation](T_Spotfire_Dxp_Data_Transformations_ChangeNameTransformation.md)class.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ChangeNameTransformation Class](T_Spotfire_Dxp_Data_Transformations_ChangeNameTransformation.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)