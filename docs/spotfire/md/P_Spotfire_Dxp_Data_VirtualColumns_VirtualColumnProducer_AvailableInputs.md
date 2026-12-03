# VirtualColumnProducerAvailableInputs Property

| VirtualColumnProducerAvailableInputs Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the signatures for any input columns that are possible to choose from as inputs.

            In a typical scenario they would be exposed either to the end user in the UI or through the api

            for an apiuser to select among. Once some are selected they can be used in[SetInputs(VirtualColumnInputIdentifier, IEnumerableDataColumnSignature)](M_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer_SetInputs.md)to set the inputs for a particular[VirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md). Each output column is

            associated with an identifier and thus the set inputs in[ConfigureColumnsCore(VirtualColumnsConfigurator)](M_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer_ConfigureColumnsCore.md).Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)