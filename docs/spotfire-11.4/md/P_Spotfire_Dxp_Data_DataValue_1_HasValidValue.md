# DataValueTHasValidValue Property

| DataValueTHasValidValue Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a value indicating whether this DataValue contains a valid value.

            If HasValidValue is false, then either IsNullValue is true or HasDataError is true, but not both.

            If HasValidValue is true, the IsNullValue and HasDataError are both false.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValueT Class](T_Spotfire_Dxp_Data_DataValue_1.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)