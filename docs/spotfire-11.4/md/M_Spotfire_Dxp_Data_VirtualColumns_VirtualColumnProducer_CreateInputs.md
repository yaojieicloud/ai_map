# VirtualColumnProducerCreateInputs Method

| VirtualColumnProducerCreateInputs Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates an VirtualColumnInputCollection associated with the given inputIdentifier.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected void CreateInputs( VirtualColumnInputIdentifier inputIdentifier )
```

##### Parameters
inputIdentifierType:[Spotfire.Dxp.Data.VirtualColumnsVirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md)The identifier used to fetch the collection later.
## Remarks

---
This method needs to be called before calling Get/SetInputs with this identifier. Typically this

            method would be called in the constructor of the deriving producer.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)