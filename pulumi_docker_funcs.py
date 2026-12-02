"""مولّد تلقائياً — مكتبة pulumi_docker لـ APL.

بولومي لدوكر.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pulumi_docker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PULUMI_DOCKER_FUNCS = {
    "بولومي_دوكر_إعداد_اوتبوتس_ريجيستري_اوث": "pulumi_docker.config.outputs.RegistryAuth",
    "بولومي_دوكر_اوتبوتس_بلوجين_جرانت_بيرميسيون": "pulumi_docker.outputs.PluginGrantPermission",
    "بولومي_دوكر_اوتبوتس_بويلدكس_بويلدير_دوكير_كونتينير": "pulumi_docker.outputs.BuildxBuilderDockerContainer",
    "بولومي_دوكر_اوتبوتس_بويلدكس_بويلدير_دوكير_كونتينير_جلب": "pulumi_docker.outputs.BuildxBuilderDockerContainer.get",
    "بولومي_دوكر_اوتبوتس_بويلدكس_بويلدير_ريموت": "pulumi_docker.outputs.BuildxBuilderRemote",
    "بولومي_دوكر_اوتبوتس_بويلدكس_بويلدير_ريموت_جلب": "pulumi_docker.outputs.BuildxBuilderRemote.get",
    "بولومي_دوكر_اوتبوتس_بويلدكس_بويلدير_كوبيرنيتيس": "pulumi_docker.outputs.BuildxBuilderKubernetes",
    "بولومي_دوكر_اوتبوتس_بويلدكس_بويلدير_كوبيرنيتيس_جلب": "pulumi_docker.outputs.BuildxBuilderKubernetes.get",
    "بولومي_دوكر_اوتبوتس_بويلدكس_بويلدير_كوبيرنيتيس_ريكويستس": "pulumi_docker.outputs.BuildxBuilderKubernetesRequests",
    "بولومي_دوكر_اوتبوتس_بويلدكس_بويلدير_كوبيرنيتيس_ريكويستس_جلب": "pulumi_docker.outputs.BuildxBuilderKubernetesRequests.get",
    "بولومي_دوكر_اوتبوتس_بويلدكس_بويلدير_كوبيرنيتيس_قيمو": "pulumi_docker.outputs.BuildxBuilderKubernetesQemu",
    "بولومي_دوكر_اوتبوتس_بويلدكس_بويلدير_كوبيرنيتيس_ليميتس": "pulumi_docker.outputs.BuildxBuilderKubernetesLimits",
    "بولومي_دوكر_اوتبوتس_بويلدكس_بويلدير_كوبيرنيتيس_ليميتس_جلب": "pulumi_docker.outputs.BuildxBuilderKubernetesLimits.get",
    "بولومي_دوكر_اوتبوتس_جلب_ريجيستري_يماج_مانيفيستس_اوث_إعداد_نتيجة": "pulumi_docker.outputs.GetRegistryImageManifestsAuthConfigResult",
    "بولومي_دوكر_اوتبوتس_جلب_ريجيستري_يماج_مانيفيستس_مانيفيست_نتيجة": "pulumi_docker.outputs.GetRegistryImageManifestsManifestResult",
    "بولومي_دوكر_اوتبوتس_جلب_نيتورك_كونتينير_نتيجة": "pulumi_docker.outputs.GetNetworkContainerResult",
    "بولومي_دوكر_اوتبوتس_جلب_نيتورك_يبام_إعداد_نتيجة": "pulumi_docker.outputs.GetNetworkIpamConfigResult",
    "بولومي_دوكر_اوتبوتس_ريجيستري_يماج_اوث_إعداد": "pulumi_docker.outputs.RegistryImageAuthConfig",
    "بولومي_دوكر_اوتبوتس_ريجيستري_يماج_بويلد": "pulumi_docker.outputs.RegistryImageBuild",
    "بولومي_دوكر_اوتبوتس_ريجيستري_يماج_بويلد_اوث_إعداد": "pulumi_docker.outputs.RegistryImageBuildAuthConfig",
    "بولومي_دوكر_اوتبوتس_ريجيستري_يماج_بويلد_اوث_إعداد_جلب": "pulumi_docker.outputs.RegistryImageBuildAuthConfig.get",
    "بولومي_دوكر_اوتبوتس_ريجيستري_يماج_بويلد_جلب": "pulumi_docker.outputs.RegistryImageBuild.get",
    "بولومي_دوكر_اوتبوتس_ريجيستري_يماج_بويلد_سيكريت": "pulumi_docker.outputs.RegistryImageBuildSecret",
    "بولومي_دوكر_اوتبوتس_ريجيستري_يماج_بويلد_وليميت": "pulumi_docker.outputs.RegistryImageBuildUlimit",
    "بولومي_دوكر_اوتبوتس_ريموت_يماج_بويلد": "pulumi_docker.outputs.RemoteImageBuild",
    "بولومي_دوكر_اوتبوتس_ريموت_يماج_بويلد_اوث_إعداد": "pulumi_docker.outputs.RemoteImageBuildAuthConfig",
    "بولومي_دوكر_اوتبوتس_ريموت_يماج_بويلد_اوث_إعداد_جلب": "pulumi_docker.outputs.RemoteImageBuildAuthConfig.get",
    "بولومي_دوكر_اوتبوتس_ريموت_يماج_بويلد_جلب": "pulumi_docker.outputs.RemoteImageBuild.get",
    "بولومي_دوكر_اوتبوتس_ريموت_يماج_بويلد_سيكريت": "pulumi_docker.outputs.RemoteImageBuildSecret",
    "بولومي_دوكر_اوتبوتس_ريموت_يماج_بويلد_وليميت": "pulumi_docker.outputs.RemoteImageBuildUlimit",
    "بولومي_دوكر_اوتبوتس_سيرفيك_إعداد_لابيل": "pulumi_docker.outputs.ServiceConfigLabel",
    "بولومي_دوكر_اوتبوتس_سيرفيك_اوث": "pulumi_docker.outputs.ServiceAuth",
    "بولومي_دوكر_اوتبوتس_سيرفيك_اوث_جلب": "pulumi_docker.outputs.ServiceAuth.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك": "pulumi_docker.outputs.ServiceTaskSpec",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_بلاسيمينت": "pulumi_docker.outputs.ServiceTaskSpecPlacement",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_بلاسيمينت_بلاتفورم": "pulumi_docker.outputs.ServiceTaskSpecPlacementPlatform",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_بلاسيمينت_جلب": "pulumi_docker.outputs.ServiceTaskSpecPlacement.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_جلب": "pulumi_docker.outputs.ServiceTaskSpec.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_ريساورسيس": "pulumi_docker.outputs.ServiceTaskSpecResources",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_ريساورسيس_ريسيرفاتيون": "pulumi_docker.outputs.ServiceTaskSpecResourcesReservation",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_ريساورسيس_ريسيرفاتيون_جلب": "pulumi_docker.outputs.ServiceTaskSpecResourcesReservation.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_ريساورسيس_ريسيرفاتيون_جينيريك_ريساورسيس": "pulumi_docker.outputs.ServiceTaskSpecResourcesReservationGenericResources",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_ريساورسيس_ريسيرفاتيون_جينيريك_ريساورسيس_جلب": "pulumi_docker.outputs.ServiceTaskSpecResourcesReservationGenericResources.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_ريساورسيس_ليميتس": "pulumi_docker.outputs.ServiceTaskSpecResourcesLimits",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_ريساورسيس_ليميتس_جلب": "pulumi_docker.outputs.ServiceTaskSpecResourcesLimits.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_ريستارت_بوليسي": "pulumi_docker.outputs.ServiceTaskSpecRestartPolicy",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_ريستارت_بوليسي_جلب": "pulumi_docker.outputs.ServiceTaskSpecRestartPolicy.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_سجل_دريفير": "pulumi_docker.outputs.ServiceTaskSpecLogDriver",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك": "pulumi_docker.outputs.ServiceTaskSpecContainerSpec",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_إعداد": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecConfig",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_إعداد_جلب": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecConfig.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_بريفيليجيس": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecPrivileges",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_بريفيليجيس_جلب": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecPrivileges.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_بريفيليجيس_سي_لينوكس_كونتيكست": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecPrivilegesSeLinuxContext",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_بريفيليجيس_كريدينتيال_سبيك": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecPrivilegesCredentialSpec",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_جلب": "pulumi_docker.outputs.ServiceTaskSpecContainerSpec.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_دنس_إعداد": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecDnsConfig",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_سيكريت": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecSecret",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_سيكريت_جلب": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecSecret.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_لابيل": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecLabel",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_ماونت": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecMount",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_ماونت_بيند_خيارات": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecMountBindOptions",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_ماونت_تمبفس_خيارات": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecMountTmpfsOptions",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_ماونت_تمبفس_خيارات_جلب": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecMountTmpfsOptions.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_ماونت_جلب": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecMount.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_ماونت_فولوم_خيارات": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecMountVolumeOptions",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_ماونت_فولوم_خيارات_جلب": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecMountVolumeOptions.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_ماونت_فولوم_خيارات_لابيل": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecMountVolumeOptionsLabel",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_هوست": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecHost",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_هيلثتشيك": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecHealthcheck",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_كونتينير_سبيك_هيلثتشيك_جلب": "pulumi_docker.outputs.ServiceTaskSpecContainerSpecHealthcheck.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_نيتوركس_ادفانسيد": "pulumi_docker.outputs.ServiceTaskSpecNetworksAdvanced",
    "بولومي_دوكر_اوتبوتس_سيرفيك_تاسك_سبيك_نيتوركس_ادفانسيد_جلب": "pulumi_docker.outputs.ServiceTaskSpecNetworksAdvanced.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_حدّث_إعداد": "pulumi_docker.outputs.ServiceUpdateConfig",
    "بولومي_دوكر_اوتبوتس_سيرفيك_حدّث_إعداد_جلب": "pulumi_docker.outputs.ServiceUpdateConfig.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_رولباك_إعداد": "pulumi_docker.outputs.ServiceRollbackConfig",
    "بولومي_دوكر_اوتبوتس_سيرفيك_رولباك_إعداد_جلب": "pulumi_docker.outputs.ServiceRollbackConfig.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_كونفيرج_إعداد": "pulumi_docker.outputs.ServiceConvergeConfig",
    "بولومي_دوكر_اوتبوتس_سيرفيك_لابيل": "pulumi_docker.outputs.ServiceLabel",
    "بولومي_دوكر_اوتبوتس_سيرفيك_نمط": "pulumi_docker.outputs.ServiceMode",
    "بولومي_دوكر_اوتبوتس_سيرفيك_نمط_جلب": "pulumi_docker.outputs.ServiceMode.get",
    "بولومي_دوكر_اوتبوتس_سيرفيك_نمط_ريبليكاتيد": "pulumi_docker.outputs.ServiceModeReplicated",
    "بولومي_دوكر_اوتبوتس_سيرفيك_يندبوينت_سبيك": "pulumi_docker.outputs.ServiceEndpointSpec",
    "بولومي_دوكر_اوتبوتس_سيرفيك_يندبوينت_سبيك_بورت": "pulumi_docker.outputs.ServiceEndpointSpecPort",
    "بولومي_دوكر_اوتبوتس_سيرفيك_يندبوينت_سبيك_بورت_جلب": "pulumi_docker.outputs.ServiceEndpointSpecPort.get",
    "بولومي_دوكر_اوتبوتس_سيكريت_لابيل": "pulumi_docker.outputs.SecretLabel",
    "بولومي_دوكر_اوتبوتس_فولوم_كلوستير": "pulumi_docker.outputs.VolumeCluster",
    "بولومي_دوكر_اوتبوتس_فولوم_كلوستير_جلب": "pulumi_docker.outputs.VolumeCluster.get",
    "بولومي_دوكر_اوتبوتس_فولوم_لابيل": "pulumi_docker.outputs.VolumeLabel",
    "بولومي_دوكر_اوتبوتس_كونتينير_بورت": "pulumi_docker.outputs.ContainerPort",
    "بولومي_دوكر_اوتبوتس_كونتينير_ديفيك": "pulumi_docker.outputs.ContainerDevice",
    "بولومي_دوكر_اوتبوتس_كونتينير_ديفيك_اقرأ_ب": "pulumi_docker.outputs.ContainerDeviceReadBp",
    "بولومي_دوكر_اوتبوتس_كونتينير_ديفيك_اقرأ_يوب": "pulumi_docker.outputs.ContainerDeviceReadIop",
    "بولومي_دوكر_اوتبوتس_كونتينير_ديفيك_اكتب_ب": "pulumi_docker.outputs.ContainerDeviceWriteBp",
    "بولومي_دوكر_اوتبوتس_كونتينير_ديفيك_اكتب_يوب": "pulumi_docker.outputs.ContainerDeviceWriteIop",
    "بولومي_دوكر_اوتبوتس_كونتينير_ديفيك_جلب": "pulumi_docker.outputs.ContainerDevice.get",
    "بولومي_دوكر_اوتبوتس_كونتينير_ديفيك_ريكويست": "pulumi_docker.outputs.ContainerDeviceRequest",
    "بولومي_دوكر_اوتبوتس_كونتينير_ديفيك_ريكويست_جلب": "pulumi_docker.outputs.ContainerDeviceRequest.get",
    "بولومي_دوكر_اوتبوتس_كونتينير_فولوم": "pulumi_docker.outputs.ContainerVolume",
    "بولومي_دوكر_اوتبوتس_كونتينير_فولوم_جلب": "pulumi_docker.outputs.ContainerVolume.get",
    "بولومي_دوكر_اوتبوتس_كونتينير_كابابيليتيس": "pulumi_docker.outputs.ContainerCapabilities",
    "بولومي_دوكر_اوتبوتس_كونتينير_لابيل": "pulumi_docker.outputs.ContainerLabel",
    "بولومي_دوكر_اوتبوتس_كونتينير_ماونت": "pulumi_docker.outputs.ContainerMount",
    "بولومي_دوكر_اوتبوتس_كونتينير_ماونت_بيند_خيارات": "pulumi_docker.outputs.ContainerMountBindOptions",
    "بولومي_دوكر_اوتبوتس_كونتينير_ماونت_تمبفس_خيارات": "pulumi_docker.outputs.ContainerMountTmpfsOptions",
    "بولومي_دوكر_اوتبوتس_كونتينير_ماونت_تمبفس_خيارات_جلب": "pulumi_docker.outputs.ContainerMountTmpfsOptions.get",
    "بولومي_دوكر_اوتبوتس_كونتينير_ماونت_جلب": "pulumi_docker.outputs.ContainerMount.get",
    "بولومي_دوكر_اوتبوتس_كونتينير_ماونت_فولوم_خيارات": "pulumi_docker.outputs.ContainerMountVolumeOptions",
    "بولومي_دوكر_اوتبوتس_كونتينير_ماونت_فولوم_خيارات_جلب": "pulumi_docker.outputs.ContainerMountVolumeOptions.get",
    "بولومي_دوكر_اوتبوتس_كونتينير_ماونت_فولوم_خيارات_لابيل": "pulumi_docker.outputs.ContainerMountVolumeOptionsLabel",
    "بولومي_دوكر_اوتبوتس_كونتينير_نيتورك_بيانات": "pulumi_docker.outputs.ContainerNetworkData",
    "بولومي_دوكر_اوتبوتس_كونتينير_نيتورك_بيانات_جلب": "pulumi_docker.outputs.ContainerNetworkData.get",
    "بولومي_دوكر_اوتبوتس_كونتينير_نيتوركس_ادفانسيد": "pulumi_docker.outputs.ContainerNetworksAdvanced",
    "بولومي_دوكر_اوتبوتس_كونتينير_نيتوركس_ادفانسيد_جلب": "pulumi_docker.outputs.ContainerNetworksAdvanced.get",
    "بولومي_دوكر_اوتبوتس_كونتينير_هوست": "pulumi_docker.outputs.ContainerHost",
    "بولومي_دوكر_اوتبوتس_كونتينير_هيلثتشيك": "pulumi_docker.outputs.ContainerHealthcheck",
    "بولومي_دوكر_اوتبوتس_كونتينير_هيلثتشيك_جلب": "pulumi_docker.outputs.ContainerHealthcheck.get",
    "بولومي_دوكر_اوتبوتس_كونتينير_وبلود": "pulumi_docker.outputs.ContainerUpload",
    "بولومي_دوكر_اوتبوتس_كونتينير_وبلود_جلب": "pulumi_docker.outputs.ContainerUpload.get",
    "بولومي_دوكر_اوتبوتس_كونتينير_وليميت": "pulumi_docker.outputs.ContainerUlimit",
    "بولومي_دوكر_اوتبوتس_نيتورك_لابيل": "pulumi_docker.outputs.NetworkLabel",
    "بولومي_دوكر_اوتبوتس_نيتورك_يبام_إعداد": "pulumi_docker.outputs.NetworkIpamConfig",
    "بولومي_دوكر_اوتبوتس_نيتورك_يبام_إعداد_جلب": "pulumi_docker.outputs.NetworkIpamConfig.get",
    "بولومي_دوكر_بروفيدير_بروفيدير": "pulumi_docker.provider.Provider",
    "بولومي_دوكر_بروفيدير_بروفيدير_ارجس": "pulumi_docker.provider.ProviderArgs",
    "بولومي_دوكر_بروفيدير_بروفيدير_تيرافورم_إعداد": "pulumi_docker.provider.Provider.terraform_config",
    "بولومي_دوكر_بلوجين_بلوجين": "pulumi_docker.plugin.Plugin",
    "بولومي_دوكر_بلوجين_بلوجين_ارجس": "pulumi_docker.plugin.PluginArgs",
    "بولومي_دوكر_بلوجين_بلوجين_جلب": "pulumi_docker.plugin.Plugin.get",
    "بولومي_دوكر_بلوجين_بلوجين_يكسيستس": "pulumi_docker.plugin.Plugin.exists",
    "بولومي_دوكر_بويلدكس_بويلدير_بويلدكس_بويلدير": "pulumi_docker.buildx_builder.BuildxBuilder",
    "بولومي_دوكر_بويلدكس_بويلدير_بويلدكس_بويلدير_ارجس": "pulumi_docker.buildx_builder.BuildxBuilderArgs",
    "بولومي_دوكر_بويلدكس_بويلدير_بويلدكس_بويلدير_جلب": "pulumi_docker.buildx_builder.BuildxBuilder.get",
    "بولومي_دوكر_بويلدكس_بويلدير_بويلدكس_بويلدير_يكسيستس": "pulumi_docker.buildx_builder.BuildxBuilder.exists",
    "بولومي_دوكر_تاج_تاج": "pulumi_docker.tag.Tag",
    "بولومي_دوكر_تاج_تاج_ارجس": "pulumi_docker.tag.TagArgs",
    "بولومي_دوكر_تاج_تاج_جلب": "pulumi_docker.tag.Tag.get",
    "بولومي_دوكر_تاج_تاج_يكسيستس": "pulumi_docker.tag.Tag.exists",
    "بولومي_دوكر_ريجيستري_يماج_ريجيستري_يماج": "pulumi_docker.registry_image.RegistryImage",
    "بولومي_دوكر_ريجيستري_يماج_ريجيستري_يماج_ارجس": "pulumi_docker.registry_image.RegistryImageArgs",
    "بولومي_دوكر_ريجيستري_يماج_ريجيستري_يماج_جلب": "pulumi_docker.registry_image.RegistryImage.get",
    "بولومي_دوكر_ريجيستري_يماج_ريجيستري_يماج_يكسيستس": "pulumi_docker.registry_image.RegistryImage.exists",
    "بولومي_دوكر_ريموت_يماج_ريموت_يماج": "pulumi_docker.remote_image.RemoteImage",
    "بولومي_دوكر_ريموت_يماج_ريموت_يماج_ارجس": "pulumi_docker.remote_image.RemoteImageArgs",
    "بولومي_دوكر_ريموت_يماج_ريموت_يماج_جلب": "pulumi_docker.remote_image.RemoteImage.get",
    "بولومي_دوكر_ريموت_يماج_ريموت_يماج_يكسيستس": "pulumi_docker.remote_image.RemoteImage.exists",
    "بولومي_دوكر_سيرفيك_إعداد_سيرفيك_إعداد": "pulumi_docker.service_config.ServiceConfig",
    "بولومي_دوكر_سيرفيك_إعداد_سيرفيك_إعداد_ارجس": "pulumi_docker.service_config.ServiceConfigArgs",
    "بولومي_دوكر_سيرفيك_إعداد_سيرفيك_إعداد_جلب": "pulumi_docker.service_config.ServiceConfig.get",
    "بولومي_دوكر_سيرفيك_إعداد_سيرفيك_إعداد_يكسيستس": "pulumi_docker.service_config.ServiceConfig.exists",
    "بولومي_دوكر_سيرفيك_سيرفيك": "pulumi_docker.service.Service",
    "بولومي_دوكر_سيرفيك_سيرفيك_ارجس": "pulumi_docker.service.ServiceArgs",
    "بولومي_دوكر_سيرفيك_سيرفيك_جلب": "pulumi_docker.service.Service.get",
    "بولومي_دوكر_سيرفيك_سيرفيك_يكسيستس": "pulumi_docker.service.Service.exists",
    "بولومي_دوكر_سيكريت_سيكريت": "pulumi_docker.secret.Secret",
    "بولومي_دوكر_سيكريت_سيكريت_ارجس": "pulumi_docker.secret.SecretArgs",
    "بولومي_دوكر_سيكريت_سيكريت_جلب": "pulumi_docker.secret.Secret.get",
    "بولومي_دوكر_سيكريت_سيكريت_يكسيستس": "pulumi_docker.secret.Secret.exists",
    "بولومي_دوكر_فولوم_فولوم": "pulumi_docker.volume.Volume",
    "بولومي_دوكر_فولوم_فولوم_ارجس": "pulumi_docker.volume.VolumeArgs",
    "بولومي_دوكر_فولوم_فولوم_جلب": "pulumi_docker.volume.Volume.get",
    "بولومي_دوكر_فولوم_فولوم_يكسيستس": "pulumi_docker.volume.Volume.exists",
    "بولومي_دوكر_كونتينير_كونتينير": "pulumi_docker.container.Container",
    "بولومي_دوكر_كونتينير_كونتينير_ارجس": "pulumi_docker.container.ContainerArgs",
    "بولومي_دوكر_كونتينير_كونتينير_جلب": "pulumi_docker.container.Container.get",
    "بولومي_دوكر_كونتينير_كونتينير_يكسيستس": "pulumi_docker.container.Container.exists",
    "بولومي_دوكر_نيتورك_نيتورك": "pulumi_docker.network.Network",
    "بولومي_دوكر_نيتورك_نيتورك_ارجس": "pulumi_docker.network.NetworkArgs",
    "بولومي_دوكر_نيتورك_نيتورك_جلب": "pulumi_docker.network.Network.get",
    "بولومي_دوكر_نيتورك_نيتورك_يكسيستس": "pulumi_docker.network.Network.exists",
    "بولومي_دوكر_يماج_يماج": "pulumi_docker.image.Image",
    "بولومي_دوكر_يماج_يماج_ارجس": "pulumi_docker.image.ImageArgs",
    "بولومي_دوكر_يماج_يماج_جلب": "pulumi_docker.image.Image.get",
    "بولومي_دوكر_يماج_يماج_يكسيستس": "pulumi_docker.image.Image.exists",
}

PULUMI_DOCKER_CONSTS = {
}

IMPORT_MODULES = ['pulumi_docker', 'pulumi_docker.buildx_builder', 'pulumi_docker.config.outputs', 'pulumi_docker.container', 'pulumi_docker.get_logs', 'pulumi_docker.get_network', 'pulumi_docker.get_plugin', 'pulumi_docker.get_registry_image', 'pulumi_docker.get_registry_image_manifests', 'pulumi_docker.get_remote_image', 'pulumi_docker.image', 'pulumi_docker.network', 'pulumi_docker.outputs', 'pulumi_docker.plugin', 'pulumi_docker.provider', 'pulumi_docker.registry_image', 'pulumi_docker.remote_image', 'pulumi_docker.secret', 'pulumi_docker.service', 'pulumi_docker.service_config', 'pulumi_docker.tag', 'pulumi_docker.volume']
IMPORT_CHECK = r"(?<![\w.])(?:pulumi_docker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PULUMI_DOCKER_HELP = [
    "# pulumi_docker - بولومي لدوكر",
]

_PULUMI_DOCKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pulumi_docker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PULUMI_DOCKER_CONSTS:
        return PULUMI_DOCKER_CONSTS[word]
    if word in PULUMI_DOCKER_FUNCS:
        return PULUMI_DOCKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PULUMI_DOCKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PULUMI_DOCKER_TOKEN.sub(_pulumi_docker_replace, text)
