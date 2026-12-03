# DisplayValueSettingsExpression Property

| DisplayValueSettingsExpression Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the expression that computes the display values of the data column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string Expression { get; set; }
```

##### Property Value
Type:String
## Remarks

---
This expression can either reference columns in the same table as the column,

            or (by way of a[ColumnRelation](T_Spotfire_Dxp_Data_ColumnRelation.md)) refer to columns in a separate table.
The expression must evaluate to a String value.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DisplayValueSettings Class](T_Spotfire_Dxp_Data_DisplayValueSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)