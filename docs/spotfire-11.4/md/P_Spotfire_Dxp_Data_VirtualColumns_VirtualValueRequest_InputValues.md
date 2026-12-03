# VirtualValueRequestInputValues Property

| VirtualValueRequestInputValues Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
The data values to compute the result value for the current request from. These values

            are provided from the inputs of the virtual column identified by the external id, and more generally the properties,

            of this request. The values are ordered in the same order as the inputs were given in the input collection. 

            If one of the inputs have been deleted an invalid value will occur in its place.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VirtualValueRequest Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)