# VirtualValueRequestSetTransientEmptyResult Method

| VirtualValueRequestSetTransientEmptyResult Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets the result value of this request to an empty value. Unlike SetEmptyResult it will

            be forgotten by the cache over time enabling new requests. This method is thus intended

            for temporary errors such as network failures etc.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VirtualValueRequest Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)