# VirtualColumnProducerConfigureColumnsCore Method

| VirtualColumnProducerConfigureColumnsCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Implement to create the columns. This method will be called each time the inputs of the producer changes

            or the GetConfigureColumnsTriggerCore fires. The purpose is to add the metadata about each output column

            that should be created and which inputs it has to the configurator. If this is the first call to the method those 

            columns will be created. 

            If there are already existing output columns those will be matched against those provided in the configurator, 

            primarily on external id, and those no longer present will be removed, new ones added and those still remaining updated 

            with the new information provided.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected abstract void ConfigureColumnsCore( VirtualColumnsConfigurator configurator )
```

##### Parameters
configuratorType:[Spotfire.Dxp.Data.VirtualColumnsVirtualColumnsConfigurator](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnsConfigurator.md)The configurator which is used to add columns. Note that this object can not be used after this call.
## Remarks

---
The names provided will be uniquified with regards to the available columns. 

            The name of an existing column will not be updated through a call to this method. Use[Name](P_Spotfire_Dxp_Data_VirtualColumns_VirtualColumn_Name.md)to set it instead.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)