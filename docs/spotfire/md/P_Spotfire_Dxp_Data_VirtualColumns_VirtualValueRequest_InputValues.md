# VirtualValueRequestInputValues Property

| VirtualValueRequestInputValues Property | Spotfire 15.1 API Reference |
| --- | --- |
The data values to compute the result value for the current request from. These values

            are provided from the inputs of the virtual column identified by the external id, and more generally the properties,

            of this request. The values are ordered in the same order as the inputs were given in the input collection. 

            If one of the inputs have been deleted an invalid value will occur in its place.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataValueTuple InputValues { get; }
```

##### Property Value
Type:[DataValueTuple](T_Spotfire_Dxp_Data_DataValueTuple.md)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VirtualValueRequest Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)