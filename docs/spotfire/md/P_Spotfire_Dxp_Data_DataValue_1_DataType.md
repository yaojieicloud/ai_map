# DataValueTDataType Property

| DataValueTDataType Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the data type corresponding to the runtime values that can be stored in this value container.

            The data type is fixed, since a data value cannot be used for values of varying types.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public override DataType DataType { get; }
```

##### Property Value
Type:[DataType](T_Spotfire_Dxp_Data_DataType.md)
## Remarks

---
For the time and and date data types, DataType.DateTime will be returned.

            That is, the subtype information is not maintained. This behaviour is not ideal and should be

            considered as a known issue which may be improved in a future release.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataValueT Class](T_Spotfire_Dxp_Data_DataValue_1.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)