# ChangeNameTransformation Constructor

| ChangeNameTransformation Constructor | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[ChangeNameTransformation](T_Spotfire_Dxp_Data_Transformations_ChangeNameTransformation.md)class.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ChangeNameTransformation Class](T_Spotfire_Dxp_Data_Transformations_ChangeNameTransformation.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)