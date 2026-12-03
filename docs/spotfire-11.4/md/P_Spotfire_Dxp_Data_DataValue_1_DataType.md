# DataValueTDataType Property

| DataValueTDataType Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the data type corresponding to the runtime values that can be stored in this value container.

            The data type is fixed, since a data value cannot be used for values of varying types.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValueT Class](T_Spotfire_Dxp_Data_DataValue_1.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)