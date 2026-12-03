# WorkerFactoryTWorker, TModelGetWorkerModelTriggerCore Method

| WorkerFactoryTWorker, TModelGetWorkerModelTriggerCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to provide a trigger that triggers 

            when the properties that the worker uses changes.

            The default implementation returns[NeverTrigger](F_Spotfire_Dxp_Framework_DocumentModel_Trigger_NeverTrigger.md).Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual Trigger GetWorkerModelTriggerCore( TModel workerModel )
```

##### Parameters
workerModelType:[TModel](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md)The worker model. Is nevernull.
##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)A trigger.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WorkerFactoryTWorker, TModel Class](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)