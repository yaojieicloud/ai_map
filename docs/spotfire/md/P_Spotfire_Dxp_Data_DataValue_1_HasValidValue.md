# DataValueTHasValidValue Property

| DataValueTHasValidValue Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets a value indicating whether this DataValue contains a valid value.

            If HasValidValue is false, then either IsNullValue is true or HasDataError is true, but not both.

            If HasValidValue is true, the IsNullValue and HasDataError are both false.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public override bool HasValidValue { get; }
```

##### Property Value
Type:Boolean
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataValueT Class](T_Spotfire_Dxp_Data_DataValue_1.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)