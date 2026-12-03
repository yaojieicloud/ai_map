# VirtualValueRequestSetTransientEmptyResult Method

| VirtualValueRequestSetTransientEmptyResult Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the result value of this request to an empty value. Unlike SetEmptyResult it will

            be forgotten by the cache over time enabling new requests. This method is thus intended

            for temporary errors such as network failures etc.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void SetTransientEmptyResult()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If the message parameter is null. |
| ArgumentException | If the message parameter is an empty string. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VirtualValueRequest Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)