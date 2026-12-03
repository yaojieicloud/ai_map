# VirtualValueRequestInputValues Property

| VirtualValueRequestInputValues Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The data values to compute the result value for the current request from. These values

            are provided from the inputs of the virtual column identified by the external id, and more generally the properties,

            of this request. The values are ordered in the same order as the inputs were given in the input collection. 

            If one of the inputs have been deleted an invalid value will occur in its place.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VirtualValueRequest Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)