# VirtualColumnProducerConfigureColumnsCore Method

| VirtualColumnProducerConfigureColumnsCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Implement to create the columns. This method will be called each time the inputs of the producer changes

            or the GetConfigureColumnsTriggerCore fires. The purpose is to add the metadata about each output column

            that should be created and which inputs it has to the configurator. If this is the first call to the method those 

            columns will be created. 

            If there are already existing output columns those will be matched against those provided in the configurator, 

            primarily on external id, and those no longer present will be removed, new ones added and those still remaining updated 

            with the new information provided.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)