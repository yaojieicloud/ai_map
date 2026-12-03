# VirtualColumnProducerGetThreadingModelCore Method

| VirtualColumnProducerGetThreadingModelCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to specify the worker

            threading model of the producer's virtual value worker.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual ThreadingModel GetThreadingModelCore()
```

##### Return Value
Type:[ThreadingModel](T_Spotfire_Dxp_Framework_Threading_ThreadingModel.md)
## Remarks

---
The default model has one dedicated thread.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)[Spotfire.Dxp.Framework.ThreadingThreadingModel](T_Spotfire_Dxp_Framework_Threading_ThreadingModel.md)[Spotfire.Dxp.Data.VirtualColumnsVirtualValueWorkerTModel](T_Spotfire_Dxp_Data_VirtualColumns_VirtualValueWorker_1.md)