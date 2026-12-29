package it.bivio.client;

import it.bivio.BivioMod;
import net.minecraft.client.model.EntityModel;
import net.minecraft.client.model.geom.ModelLayerLocation;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;
import net.minecraft.client.renderer.entity.state.LivingEntityRenderState;
import net.minecraft.util.Mth;

/** Corpo corazzato, testa a clessidra, ingranaggio e sei lame fluttuanti. */
public class SentinellaModel extends EntityModel<LivingEntityRenderState> {
    public static final ModelLayerLocation LAYER = new ModelLayerLocation(BivioMod.id("sentinella"), "main");
    private final ModelPart testa, braccioD, braccioS, gambaD, gambaS, ingranaggio;
    private final ModelPart[] lame = new ModelPart[6];

    public SentinellaModel(ModelPart root) {
        super(root);
        testa = root.getChild("testa");
        braccioD = root.getChild("braccio_d");
        braccioS = root.getChild("braccio_s");
        gambaD = root.getChild("gamba_d");
        gambaS = root.getChild("gamba_s");
        ingranaggio = root.getChild("ingranaggio");
        for (int i = 0; i < 6; i++) lame[i] = root.getChild("lama" + i);
    }

    private static void parte(PartDefinition r, String nome, int u, int v,
                              float x, float y, float z, int w, int h, int d, float px, float py, float pz) {
        r.addOrReplaceChild(nome, CubeListBuilder.create().texOffs(u, v).addBox(x, y, z, w, h, d),
                PartPose.offset(px, py, pz));
    }

    public static LayerDefinition layer() {
        MeshDefinition mesh = new MeshDefinition();
        PartDefinition r = mesh.getRoot();
        PartDefinition t = r.addOrReplaceChild("testa", CubeListBuilder.create()
                .texOffs(0, 0).addBox(-4, -10, -4, 8, 3, 8)
                .texOffs(32, 0).addBox(-2, -7, -2, 4, 4, 4)
                .texOffs(0, 0).addBox(-4, -3, -4, 8, 3, 8), PartPose.offset(0, -2, 0));
        t.addOrReplaceChild("visiera", CubeListBuilder.create().texOffs(48, 0).addBox(-3, -9, -4.5f, 6, 1, 1),
                PartPose.ZERO);
        parte(r, "corpo", 0, 16, -5, -2, -3, 10, 14, 6, 0, 0, 0);
        parte(r, "braccio_d", 32, 16, -4, -2, -2, 4, 14, 4, -5, 1, 0);
        parte(r, "braccio_s", 32, 16, 0, -2, -2, 4, 14, 4, 5, 1, 0);
        parte(r, "gamba_d", 48, 16, -2, 0, -2, 4, 12, 4, -2.5f, 12, 0);
        parte(r, "gamba_s", 48, 16, -2, 0, -2, 4, 12, 4, 2.5f, 12, 0);
        PartDefinition g = r.addOrReplaceChild("ingranaggio", CubeListBuilder.create(), PartPose.offset(0, 4, 5));
        for (int i = 0; i < 8; i++) {
            float a = i * Mth.PI / 4;
            parte(g, "dente" + i, 0, 40, -1, -1, 0, 2, 2, 1, Mth.cos(a) * 5, Mth.sin(a) * 5, 0);
        }
        for (int i = 0; i < 6; i++) parte(r, "lama" + i, 16, 40, -0.5f, -5, -1, 1, 10, 2, 0, 2, 0);
        return LayerDefinition.create(mesh, 64, 64);
    }

    @Override
    public void setupAnim(LivingEntityRenderState s) {
        super.setupAnim(s);
        testa.yRot = s.yRot * Mth.DEG_TO_RAD;
        testa.xRot = s.xRot * Mth.DEG_TO_RAD;
        float passo = Mth.cos(s.walkAnimationPos * 0.6662f) * s.walkAnimationSpeed;
        gambaD.xRot = passo * 1.3f;
        gambaS.xRot = -passo * 1.3f;
        braccioD.xRot = -passo;
        braccioS.xRot = passo;
        ingranaggio.zRot = s.ageInTicks * 0.07f;
        for (int i = 0; i < 6; i++) {
            float a = s.ageInTicks * 0.05f + i * Mth.PI / 3;
            lame[i].x = Mth.cos(a) * 11;
            lame[i].z = Mth.sin(a) * 11;
            lame[i].y = 4 + Mth.sin(s.ageInTicks * 0.12f + i) * 2;
            lame[i].yRot = -a;
        }
    }
}
