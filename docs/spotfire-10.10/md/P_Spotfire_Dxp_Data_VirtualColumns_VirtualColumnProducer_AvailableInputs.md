# VirtualColumnProducerAvailableInputs Property

| VirtualColumnProducerAvailableInputs Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the signatures for any input columns that are possible to choose from as inputs.

            In a typical scenario they would be exposed either to the end user in the UI or through the api

            for an apiuser to select among. Once some are selected they can be used in[SetInputs(VirtualColumnInputIdentifier, IEnumerableDataColumnSignature)](M_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer_SetInputs.md)to set the inputs for a particular[VirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md). Each output column is

            associated with an identifier and thus the set inputs in[ConfigureColumnsCore(VirtualColumnsConfigurator)](M_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer_ConfigureColumnsCore.md).Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected VirtualColumnAvailableInputCollection AvailableInputs { get; }
```

##### Property Value
Type:[VirtualColumnAvailableInputCollection](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnAvailableInputCollection.md)
## Remarks

---
This will exclude any columns that are produced by the producer itself or otherwise dependent on

            the producer.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)