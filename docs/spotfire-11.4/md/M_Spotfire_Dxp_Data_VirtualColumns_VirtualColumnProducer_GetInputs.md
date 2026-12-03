# VirtualColumnProducerGetInputs Method

| VirtualColumnProducerGetInputs Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the inputs for the given identifier.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected VirtualColumnInputCollection GetInputs( VirtualColumnInputIdentifier inputIdentifier )
```

##### Parameters
inputIdentifierType:[Spotfire.Dxp.Data.VirtualColumnsVirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md)The identifier.
##### Return Value
Type:[VirtualColumnInputCollection](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputCollection.md)The collection of inputs.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If CreateInputs have not been called before calling this method. |

## Remarks

---
The identifier needs to have been used in a call to[CreateInputs(VirtualColumnInputIdentifier)](M_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer_CreateInputs.md)before calling this method.

            Typically this method and SetInputs would be reexposed to an api-user of the implementation as a property.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)