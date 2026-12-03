# DataValueTHasValidValue Property

| DataValueTHasValidValue Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets a value indicating whether this DataValue contains a valid value.

            If HasValidValue is false, then either IsNullValue is true or HasDataError is true, but not both.

            If HasValidValue is true, the IsNullValue and HasDataError are both false.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataValueT Class](T_Spotfire_Dxp_Data_DataValue_1.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)