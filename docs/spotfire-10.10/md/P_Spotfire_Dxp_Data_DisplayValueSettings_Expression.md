# DisplayValueSettingsExpression Property

| DisplayValueSettingsExpression Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the expression that computes the display values of the data column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9
## See Also

---

##### Reference
[DisplayValueSettings Class](T_Spotfire_Dxp_Data_DisplayValueSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)