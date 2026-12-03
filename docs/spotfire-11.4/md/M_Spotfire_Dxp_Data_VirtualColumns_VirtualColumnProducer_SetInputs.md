# VirtualColumnProducerSetInputs Method

| VirtualColumnProducerSetInputs Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the inputs for the given identifier. Setting the inputs causes configurecolumnscore to happen. Any previous

            inputs for this identifier are replaced.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected void SetInputs( VirtualColumnInputIdentifier inputIdentifier, IEnumerable<DataColumnSignature> signatures )
```

##### Parameters
inputIdentifierType:[Spotfire.Dxp.Data.VirtualColumnsVirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md)The identifier.signaturesType:System.Collections.GenericIEnumerable[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)The signatures to set.
##### Return Value
Type:The collection of inputs.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If CreateInputs have not been called before calling this method. |

## Remarks

---
The identifier needs to have been used in a call to createinputs before calling this method.

            Typically this method and SetInputs would be reexposed to an api-user of the implementation as a property.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)