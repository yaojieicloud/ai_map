# DataValueTDataType Property

| DataValueTDataType Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the data type corresponding to the runtime values that can be stored in this value container.

            The data type is fixed, since a data value cannot be used for values of varying types.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataValueT Class](T_Spotfire_Dxp_Data_DataValue_1.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)